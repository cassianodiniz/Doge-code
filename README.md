<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/doge-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/doge.png">
    <img src="assets/doge.png" width="256" alt="Doge programador em pixel art">
  </picture>
</p>

<h1 align="center">Doge code</h1>

<p align="center">🐕 smart shibie. many code. sniff sniff. such programmin. amaze software. wow.</p>

Três skills em português para o Claude Code e o Codex.

| Quando usar | Skill | O que ela faz |
| --- | --- | --- |
| Você ainda está decidindo o que construir | [`$wow-discovery`](skills/wow-discovery/SKILL.md) | Define o problema, compara soluções e registra as decisões em um documento de design. |
| Você já sabe qual funcionalidade quer | [`$spec-doge`](skills/spec-doge/SKILL.md) | Prepara um plano para aprovação, implementa em etapas e pede uma revisão independente. |
| Você quer revisar uma PR antes do merge | [`$build-shibie-review`](skills/build-shibie-review/SKILL.md) | Verifica os achados e publica uma única revisão no GitHub, com um resumo, comentários nas linhas do código e um veredito. |

## Instalação pelo GitHub

O repositório é privado. Antes de instalar em um computador novo, entre na sua conta do GitHub nele:

```bash
gh auth login
gh auth setup-git
```

### Claude Code

```bash
claude plugin marketplace add cassianodiniz/Doge-code
claude plugin install doge-code@doge-code
```

Abra uma sessão nova e use `/doge-code:wow-discovery`, `/doge-code:spec-doge` ou `/doge-code:build-shibie-review`.

Para atualizar:

```bash
claude plugin marketplace update doge-code
claude plugin update doge-code@doge-code
```

### Codex

```bash
codex plugin marketplace add cassianodiniz/Doge-code
codex plugin add doge-code@doge-code
```

Abra uma sessão nova e use `$wow-discovery`, `$spec-doge` ou `$build-shibie-review`.

Para atualizar:

```bash
codex plugin marketplace upgrade doge-code
codex plugin add doge-code@doge-code
```

### Atalhos locais

Se as mesmas skills já aparecem por atalhos locais, use só os atalhos ou só o plugin. Os dois juntos criam entradas duplicadas.

### Nova versão

Ao mudar uma skill, aumente `version` nos três manifestos: `plugin.json`, `.codex-plugin/plugin.json` e `.claude-plugin/plugin.json`. Sem isso, o Claude Code não entrega a mudança a quem já instalou.

## Exemplos

No Codex, use `$`. No Claude Code, troque `$` por `/doge-code:`.

> $wow-discovery Quero que duas pessoas possam editar o mesmo arquivo. Que problemas precisamos resolver primeiro?

> $spec-doge Planeje um aviso quando alguém tentar salvar uma versão desatualizada do arquivo.

> $build-shibie-review Revise a PR desta branch em português.

`build-shibie-review` usa Python 3 e o GitHub CLI (`gh`) autenticado para publicar a revisão. Por padrão, escreve em inglês. Para receber a revisão em português, indique o idioma no pedido.

## Créditos e licenças

As três skills são traduções e adaptações para o português do catálogo do [Tech Leads Club](https://github.com/tech-leads-club/agent-skills). A ativação é manual no Claude Code e no Codex.

- **wow-discovery** vem de [tlc-discover 0.10.0](https://github.com/tech-leads-club/agent-skills/tree/5f4930b79f6b9f2e7df76d4dc21376a88e95b5e0/packages/skills-catalog/skills/%28development%29/tlc-discover).
- **spec-doge** vem de [tlc-spec-lean 3.4.0](https://github.com/tech-leads-club/agent-skills/tree/5f4930b79f6b9f2e7df76d4dc21376a88e95b5e0/packages/skills-catalog/skills/%28development%29/tlc-spec-lean), derivada de `tlc-spec-driven` de [Felipe Rodrigues](https://github.com/felipfr), `tlc-plan` e `tlc-implement`. A adaptação também ajusta o validador de planos e seus testes.
- **build-shibie-review** é a tradução de [the-judge 1.4.0](https://github.com/tech-leads-club/agent-skills/tree/5f4930b79f6b9f2e7df76d4dc21376a88e95b5e0/packages/skills-catalog/skills/%28quality%29/the-judge), de [Felipe Rodrigues](https://github.com/felipfr). A tradução preserva os comandos internos e os três scripts originais.

As instruções das skills seguem a [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br). Os scripts do Tech Leads Club seguem a [licença MIT](THIRD_PARTY_NOTICES.md).
