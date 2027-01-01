#!/usr/bin/env python3
# Use apenas a biblioteca padrão, sem rede. Uma importação ausente nunca pode liberar a publicação.
import json
import re
import sys
import unicodedata

SEVERITIES = ("blocker", "should-fix", "nit", "pre-existing")
EMOJI = {"blocker": "\U0001F534", "should-fix": "\U0001F7E0", "nit": "\U0001F7E1", "pre-existing": "\U0001F7E3"}
GITHUB_EVENTS = {
    "APROVAR": "APPROVE",
    "COMENTAR": "COMMENT",
    "SOLICITAR_ALTERAÇÕES": "REQUEST_CHANGES",
}
VERDICTS = tuple(GITHUB_EVENTS)
MAX_NITS = 5
CAPS = {"blocker": (900, 10), "should-fix": (900, 10), "nit": (400, 10), "pre-existing": (900, 10)}

# Vocabulário de references/comment-voice.md. Uma palavra já cobre as
# expressões que a contêm, como "parabéns" em "meus parabéns".
BANNED_WORDS = (
    "obviamente", "simplesmente", "ademais", "parabéns", "incrível",
    "desculpe", "desculpa", "desculpas", "otimizar", "alavancar", "crucial",
    "decisivo", "tapeçaria", "elevar", "fomentar", "ressaltar", "panorama",
)
BANNED_PHRASES = (
    "você esqueceu", "você deixou passar", "excelente trabalho", "belo trabalho",
    "ótimo trabalho", "bom trabalho", "bem observado", "espero ter ajudado",
    "espero que ajude", "me avise", "fique à vontade", "sinta-se à vontade",
    "terei prazer em", "vale destacar", "vale a pena notar", "vale notar",
    "observe que", "note que", "só um aviso", "como você pode ver",
    "obrigado por", "agradeço por", "acho que talvez", "talvez seja o caso de considerar",
    "você talvez queira", "seria benéfico", "mergulhar em", "sem atritos",
    "prova de", "além disso", "com toda certeza",
)
NOT_BUT = re.compile(r"\bnao (?:apenas|so|somente)\b.{0,80}\bmas\b")
BANNED_OPENERS = (
    "deixa eu", "vou", "olhando", "primeiro,", "então,", "claro",
    "certo,", "tudo bem", "ótimo", "primeiramente", "bom,",
)
INTERNAL_REF = re.compile(r"^.+:\d+$")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return " ".join(s.lower().split())


def strip_code(s: str) -> str:
    s = re.sub(r"```.*?```", " ", s, flags=re.S)
    s = re.sub(r"`[^`\n]*`", " ", s)
    return s


def text_violations(raw: str, label: str) -> list:
    out = []
    stripped = strip_code(raw)
    if "\u2014" in stripped or "\u2013" in stripped:
        out.append(f"{label}: travessão ou meia-risca")
    if "!" in stripped:
        out.append(f"{label}: ponto de exclamação")
    n = norm(stripped)
    for w in BANNED_WORDS:
        if re.search(r"\b" + re.escape(norm(w)) + r"\b", n):
            out.append(f"{label}: palavra proibida '{w}'")
    for p in BANNED_PHRASES:
        if re.search(r"\b" + re.escape(norm(p)) + r"\b", n):
            out.append(f"{label}: expressão proibida '{p}'")
    if NOT_BUT.search(n):
        out.append(f"{label}: construção 'não só/apenas/somente X, mas Y'")
    return out


def opener_violation(body: str, label: str) -> list:
    first = body.strip()
    for e in EMOJI.values():
        first = first.replace(e, "", 1)
    first = norm(first.strip().split("\n", 1)[0])
    for op in BANNED_OPENERS:
        end = r"\b" if op[-1].isalnum() else ""
        if re.match(re.escape(norm(op)) + end, first):
            return [f"{label}: a primeira linha começa com '{op}'. Comece pelo problema."]
    return []


def check_finding(i: int, f: dict) -> list:
    v = []
    sev = f.get("severity")
    label = f"F{i} ({f.get('path', '?')}:{f.get('line', '-')})"
    if sev not in SEVERITIES:
        return [f"{label}: gravidade inválida '{sev}'"]
    body = f.get("body", "")
    if not body.strip():
        return [f"{label}: comentário vazio"]
    if not body.strip().startswith(EMOJI[sev]):
        v.append(f"{label}: o comentário de gravidade '{sev}' deve começar com {EMOJI[sev]}")
    if sev == "pre-existing":
        if f.get("line") is not None:
            v.append(f"{label}: achados 'pre-existing' aparecem apenas no resumo. Remova 'line'.")
    else:
        if not f.get("path") or not isinstance(f.get("line"), int) or f["line"] < 1:
            v.append(f"{label}: '{sev}' exige 'path' e 'line' com um inteiro >= 1 que indique uma linha do diff")
    ev = f.get("evidence") or []
    if sev in ("blocker", "should-fix") and not ev:
        v.append(f"{label}: '{sev}' exige pelo menos uma evidência")
    for e in ev:
        t, ref = e.get("type"), e.get("ref", "")
        if t == "internal" and not INTERNAL_REF.match(ref):
            v.append(f"{label}: a evidência interna '{ref}' deve seguir o formato caminho:linha")
        elif t == "external" and not ref.startswith("https://"):
            v.append(f"{label}: a evidência externa deve ser uma URL HTTPS. Valor recebido: '{ref}'")
        elif t == "repro" and not ref.strip():
            v.append(f"{label}: a evidência 'repro' deve conter o comando que reproduz o que foi alegado")
        elif t not in ("internal", "external", "repro"):
            v.append(f"{label}: tipo de evidência inválido '{t}'. Use 'internal', 'external' ou 'repro'.")
    max_chars, max_lines = CAPS[sev]
    if len(body) > max_chars:
        v.append(f"{label}: o comentário tem {len(body)} caracteres e excede o limite de {max_chars}")
    if body.count("\n") + 1 > max_lines:
        v.append(f"{label}: o comentário excede {max_lines} linhas")
    v += text_violations(body, label)
    v += opener_violation(body, label)
    return v


def check_summary(summary: str) -> list:
    v = []
    if "tl;dr" not in summary.lower():
        v.append("RESUMO: falta a seção TL;DR")
    if not re.search(r"lint[ -]?rule", summary, re.I):
        v.append("RESUMO: falta a seção 'Promote to lint rule' (escreva 'none' se estiver vazia)")
    v += text_violations(summary, "RESUMO")
    return v


def local_verdict(value):
    # Arquivos findings.json antigos usam o evento do GitHub como veredito.
    for verdict, event in GITHUB_EVENTS.items():
        if value == event:
            return verdict
    return value


def check_verdict(verdict: str, findings: list, carryover: dict) -> list:
    sevs = {f.get("severity") for f in findings}
    open_blockers = ("blocker" in sevs) or carryover.get("blocker", 0) > 0
    open_shouldfix = ("should-fix" in sevs) or carryover.get("should-fix", 0) > 0
    if open_blockers:
        expected = "SOLICITAR_ALTERAÇÕES"
    elif open_shouldfix:
        expected = "COMENTAR"
    else:
        expected = "APROVAR"
    if verdict != expected:
        return [f"VEREDITO: '{verdict}' diverge dos achados e das pendências em 'carryover'. Esperado: '{expected}'"]
    return []


def check_round(round_n: int, data: dict, findings: list, summary: str) -> list:
    v = []
    if not isinstance(round_n, int) or round_n < 1:
        return [f"RODADA: 'round' deve ser um inteiro >= 1. Valor recebido: {round_n!r}"]
    carry = data.get("carryover")
    if round_n >= 2:
        if not isinstance(carry, dict):
            v.append("RODADA: a partir da segunda rodada, 'carryover' deve informar quantos achados anteriores continuam em aberto (zero é válido)")
        for f in findings:
            if f.get("severity") != "blocker":
                v.append(f"RODADA: a rodada {round_n} só permite publicar NOVOS bloqueios. Inclua '{f.get('severity')}' em {f.get('path', '?')} apenas na tabela de resolução ou omita o achado.")
        if not re.search(r"resolu", summary, re.I):
            v.append("RODADA: a partir da segunda rodada, o resumo exige uma seção de resolução que relacione todos os achados anteriores")
    if carry is not None:
        for k in carry:
            if k not in ("blocker", "should-fix"):
                v.append(f"RODADA: chave '{k}' inválida em 'carryover'. Use 'blocker' e 'should-fix'.")
    return v


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: review_gate.py findings.json", file=sys.stderr)
        return 2
    try:
        data = json.loads(open(sys.argv[1], encoding="utf-8").read())
    except (OSError, json.JSONDecodeError) as e:
        print(f"Entrada inválida: {e}", file=sys.stderr)
        return 2

    violations = []
    verdict = local_verdict(data.get("verdict"))
    if verdict not in VERDICTS:
        violations.append(f"VEREDITO: '{verdict}' não está entre os valores permitidos {VERDICTS}")
    findings = data.get("findings")
    if not isinstance(findings, list):
        violations.append("ESTRUTURA: 'findings' deve ser uma lista")
        findings = []
    summary = data.get("summary", "")
    if not summary.strip():
        violations.append("ESTRUTURA: 'summary' é obrigatório")

    nits = sum(1 for f in findings if f.get("severity") == "nit")
    if nits > MAX_NITS:
        violations.append(f"NITS: {nits} achados 'nit' excedem o limite de {MAX_NITS}. Inclua o excedente na contagem do resumo.")

    round_n = data.get("round", 1)
    carryover = data.get("carryover") or {}
    for i, f in enumerate(findings, 1):
        violations += check_finding(i, f)
    violations += check_summary(summary)
    violations += check_round(round_n, data, findings, summary)
    if verdict in VERDICTS:
        violations += check_verdict(verdict, findings, carryover)
        if data["verdict"] not in summary:
            violations.append(f"RESUMO: o TL;DR deve conter o veredito literal '{data['verdict']}'")

    if violations:
        for x in violations:
            print(x)
        print(f"\nValidação reprovada (violações: {len(violations)})")
        return 1
    print(f"Validação aprovada (achados: {len(findings)}, veredito: {verdict})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
