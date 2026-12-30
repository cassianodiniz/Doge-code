<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/doge-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/doge.png">
    <img src="assets/doge.png" width="256" alt="Doge programador em pixel art">
  </picture>
</p>

<h1 align="center">Doge code</h1>

<p align="center">🐕 smart shibe. many code. such programmin. amaze software. wow.</p>

Duas skills em português para o Claude Code e o Codex.

| Quando usar | Skill | O que ela faz |
| --- | --- | --- |
| Você ainda está decidindo o que construir | [`$much-discovery`](skills/much-discovery/SKILL.md) | Define o problema, compara soluções e registra as decisões em um documento de design. |
| Você já sabe qual funcionalidade quer | [`$very-software`](skills/very-software/SKILL.md) | Prepara um plano para aprovação, implementa em etapas e pede uma revisão independente. |

## Instalação pelo GitHub

O repositório é privado. Antes de instalar em um computador novo, entre na sua conta do GitHub nele:

```bash
gh auth login
gh auth setup-git
```

### Claude Code

```bash
claude plugin marketplace add cassianodiniz/Doge-code
claude plugin install doge-dev-skills@doge-dev-skills
```

Abra uma sessão nova e use `/doge-dev-skills:much-discovery` ou `/doge-dev-skills:very-software`.

Para atualizar:

```bash
claude plugin marketplace update doge-dev-skills
claude plugin update doge-dev-skills@doge-dev-skills
```

### Codex

```bash
codex plugin marketplace add cassianodiniz/Doge-code
codex plugin add doge-dev-skills@doge-dev-skills
```

Abra uma sessão nova e use `$much-discovery` ou `$very-software`.

Para atualizar:

```bash
codex plugin marketplace upgrade doge-dev-skills
codex plugin add doge-dev-skills@doge-dev-skills
```

### Atalhos locais

Se as duas skills já aparecem por atalhos locais, use só os atalhos ou só o plugin. Os dois juntos criam entradas duplicadas.

### Nova versão

Ao mudar uma skill, aumente `version` nos três manifestos: `plugin.json`, `.codex-plugin/plugin.json` e `.claude-plugin/plugin.json`. Sem isso, o Claude Code não entrega a mudança a quem já instalou.

## Exemplo

No Codex, use `$`. No Claude Code, troque `$` por `/doge-dev-skills:`.

> $much-discovery Quero que duas pessoas possam editar o mesmo arquivo. Que problemas precisamos resolver primeiro?

> $very-software Planeje um aviso quando alguém tentar salvar uma versão desatualizada do arquivo.

## Créditos e licenças

Estas duas skills são traduções e adaptações em português do [Tech Leads Club](https://github.com/tech-leads-club/agent-skills), com novos nomes e ativação manual.

- **much-discovery** vem de [tlc-discover 0.10.0](https://github.com/tech-leads-club/agent-skills/tree/5f4930b79f6b9f2e7df76d4dc21376a88e95b5e0/packages/skills-catalog/skills/%28development%29/tlc-discover).
- **very-software** vem de [tlc-spec-lean 3.4.0](https://github.com/tech-leads-club/agent-skills/tree/5f4930b79f6b9f2e7df76d4dc21376a88e95b5e0/packages/skills-catalog/skills/%28development%29/tlc-spec-lean), derivada de `tlc-spec-driven` de [Felipe Rodrigues](https://github.com/felipfr), `tlc-plan` e `tlc-implement`. A adaptação também ajusta o validador de planos e seus testes.

As instruções das skills seguem a [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br). Os scripts do Tech Leads Club seguem a [licença MIT](THIRD_PARTY_NOTICES.md).
