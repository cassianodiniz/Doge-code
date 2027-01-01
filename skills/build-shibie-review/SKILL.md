---
name: build-shibie-review
description: 'Revisa uma PR e publica uma única revisão no GitHub via gh, com comentários nas linhas do código. Primeiro executa as verificações do repositório e consulta fontes oficiais atuais antes de afirmar algo sobre bibliotecas ou APIs externas. Avalia a lógica, a segurança, a estrutura (code judo, crescimento de código espaguete e tamanho dos arquivos) e os excessos de código gerado por IA, inclusive comentários inúteis. Exige evidências, valida os comentários e decide o veredito (APROVAR, COMENTAR, SOLICITAR_ALTERAÇÕES) pela gravidade. Use para revisar uma PR, branch ou diff antes do merge, com pedidos como "revise esse PR", "faca o code review", "julgue esse PR", "review a PR", "judge this PR", "review this branch or diff before merge" ou "run build-shibie-review". NÃO use para revisar textos ou documentos, corrigir falhas de CI, resolver conflitos de merge, implementar a correção ou responder a comentários de revisão (use gh-address-comments).'
disable-model-invocation: true
license: CC-BY-4.0
metadata:
  author: Felipe Rodrigues - github.com/felipfr
  version: 1.4.0
---

# build-shibie-review

Revise a pull request (PR) com o rigor de um engenheiro sênior. Publique poucos comentários, todos sustentados por evidências, em uma única revisão no GitHub. Três achados relevantes ajudam mais do que quinze observações que tomam o tempo de quem escreveu o código.

## Regras obrigatórias

Leia estas regras antes de começar. Elas têm prioridade sobre todas as outras instruções desta skill.

1. **Sem evidência, não publique.** Para afirmar algo sobre o código do repositório, leia o arquivo e confira a referência `file:line`. Para afirmações sobre bibliotecas, APIs, frameworks, versões, recursos descontinuados, vulnerabilidades ou boas práticas, cite a URL de uma fonte oficial consultada nesta revisão.
2. **Nunca confie na memória para descrever o comportamento de uma dependência.** Antes de afirmar como uma biblioteca, API ou framework funciona, consulte a documentação oficial atual, o histórico de mudanças ou os avisos de segurança. Se a pesquisa for inconclusiva, transforme o achado em pergunta ou descarte-o. O que o modelo aprendeu no treinamento pode estar desatualizado.
3. **Limite as observações menores.** Publique no máximo cinco comentários `nit` nas linhas do código. Informe no resumo quantos ficaram de fora. Se houver problemas estruturais, concentre a revisão nos poucos pontos relevantes que você consegue sustentar com segurança.
4. **Deixe as verificações automáticas a cargo das ferramentas do projeto.** Execute primeiro os linters, os verificadores de tipos e os testes direcionados da etapa 1. Exclua dos comentários tudo o que essas ferramentas apontarem.
5. **Valide cada comentário e o resumo.** Só publique depois que [`scripts/review_gate.py`](scripts/review_gate.py) terminar com código de saída 0. Não há exceções nem liberação manual.
6. **Quem pede a revisão escolhe o idioma. Use por padrão o português. Deixe o inglês para usar algumas frases espontâneas e bem-humoradas no estilo dogespark (meme doge).** Se o pedido indicar um idioma ("judge this PR in Portuguese", "revise em português"), escreva toda a revisão nesse idioma, com naturalidade, correção e acentuação completa. Nunca reduza o texto a ASCII. Sem pedido explícito, escreva em português. Preserve sempre os vereditos (APROVAR, COMENTAR, SOLICITAR_ALTERAÇÕES), identificadores de código, textos citados literalmente e saídas das ferramentas.
7. **Reserve os tokens para o que exige julgamento.** Leia apenas o diff e os arquivos alterados. Para investigar um achado, consulte também, se necessário, as funções que chamam o código em questão ou que ele chama diretamente. Nunca carregue o repositório inteiro. Deixe a detecção por expressão regular para [`scripts/scan_bypasses.py`](scripts/scan_bypasses.py). Quando for possível detectar um problema de forma determinística, proponha uma regra de lint para reduzir o trabalho nas próximas revisões.
8. **Faça a revisão completa na primeira rodada.** Apresente de uma só vez tudo o que já é visível na rodada 1. Nunca guarde um achado para depois. Comentários a conta-gotas tornam a revisão interminável. Nas rodadas seguintes, confira as correções e respeite as regras de encerramento descritas adiante.

## Gravidade e veredito

| Gravidade | Emoji | Definição | Efeito no veredito |
| --- | --- | --- | --- |
| blocker | 🔴 | Muda a decisão de fazer o merge. Exemplos incluem perda de dados, falha de segurança explorável, cálculo financeiro incorreto, falha de autenticação, migração irreversível ou dados pessoais identificáveis nos logs. | SOLICITAR_ALTERAÇÕES |
| should-fix | 🟠 | Defeito real que pode ser corrigido sem bloquear o merge. | COMENTAR |
| nit | 🟡 | Detalhe menor. Comente no máximo cinco nas linhas do código e conte os demais no resumo. | Nenhum |
| pre-existing | 🟣 | Problema que já existia antes da PR. Registre apenas no resumo. | Nenhum |

Se houver pelo menos um 🔴, use SOLICITAR_ALTERAÇÕES. Sem 🔴 nem 🟠, use APROVAR. Nos demais casos, use COMENTAR.

**Quando a PR é de quem faz a revisão.** O GitHub retorna 422 ao receber APROVAR ou SOLICITAR_ALTERAÇÕES na própria PR. Quando a autoria da PR coincide com a conta autenticada no `gh`, [`scripts/post_review.py`](scripts/post_review.py) publica como COMENTAR e acrescenta uma linha ao rodapé do resumo com o veredito pretendido. O TL;DR já traz esse veredito. O rodapé explica a restrição da API. Mantenha esse comportamento.

## Como fazer a revisão

Nos comandos abaixo, [`scripts/`](scripts/) e [`references/`](references/) são pastas desta skill. Mantenha o diretório de trabalho no repositório da PR e, se necessário, use o caminho completo até cada script. Use o mesmo caminho para `findings.json` na validação e na publicação.

### Etapa 0. Identifique o contexto

```bash
gh pr view --json number,title,body,author,url,baseRefName,headRefName,additions,deletions,changedFiles
gh api user --jq .login
gh pr diff <number>
gh pr view <number> --json files --jq '.files[].path'
```

Classifique cada arquivo alterado como **principal** (`core`) ou **mecânico** (`mechanical`). Código gerado, lockfiles, snapshots, dependências copiadas para o repositório, artefatos de build e saídas de migrações são mecânicos. Pule esses arquivos e liste-os no resumo. Identifique também o código que mudou de lugar. Quando três ou mais linhas consecutivas saírem de um ponto e aparecerem idênticas em outro, trate-as como um deslocamento. Não as revise novamente como código novo.

Descubra em que rodada está. Busque suas revisões anteriores desta PR.

```bash
gh api repos/{owner}/{repo}/pulls/{number}/reviews --jq '[.[] | select(.user.login=="<gh-login>") | {id, submitted_at, body}]'
```

Se não houver revisão anterior, você está na rodada 1. Siga todas as etapas. Se já houver uma revisão, recupere a tabela de achados com os IDs do resumo mais recente e siga as regras de encerramento das rodadas seguintes. Não repita a revisão completa.

Se o diff ultrapassar cerca de 400 linhas alteradas nos arquivos principais e o ambiente oferecer subagentes, execute as análises da etapa 3 em paralelo, com um subagente para cada uma. Nos demais casos, faça as análises em sequência. A revisão deve funcionar também sem subagentes.

### Etapa 1. Execute as verificações automáticas

Descubra como o repositório executa o lint, a verificação de tipos e os testes dos arquivos alterados. Consulte os scripts em `package.json`, o `Makefile`, o `pyproject.toml` e a configuração de CI. Execute essas verificações. Se a CI já incluir ferramentas de segurança para dependências, infraestrutura como código (IaC) ou análise estática (SAST), execute-as também ou leia os resultados atuais. Registre os resultados. Concentre sua revisão no que essas ferramentas deixam de detectar. Se o repositório não tiver essas ferramentas, informe isso no resumo e prossiga sem instalar nada.

Em seguida, procure trechos que contornam verificações.

```bash
gh pr diff <number> | python3 scripts/scan_bypasses.py
```

O script imprime `path:line  category  content` para cada marcador acrescentado pelo diff. Ele identifica diretivas de supressão, testes ignorados, verificações de TLS ou de tipos desativadas, erros silenciados e uso de pausas para sincronizar operações. Examine cada ocorrência na análise F antes de decidir se há um problema. Uma supressão com justificativa e link para uma issue é aceitável. Uma supressão sem explicação merece um apontamento. O script evita gastar tokens do modelo com o que uma expressão regular já detecta.

### Etapa 2. Pesquise as fontes oficiais

Liste todas as dependências e interfaces externas afetadas pelo diff. Confira no manifesto e no lockfile quais dependências entraram ou mudaram de versão. Inclua as APIs chamadas, os recursos de frameworks usados e os recursos da linguagem cujo comportamento depende da versão.

Para cada item, consulte a documentação oficial atual, as notas de versão e os avisos de segurança. Registre todas as URLs consultadas para incluí-las no resumo. Esta etapa é obrigatória mesmo quando você tem certeza da resposta. A confiança na memória é justamente o erro que a pesquisa evita. Se o diff não envolver dependências nem interfaces externas, registre isso na seção de pesquisa.

### Etapa 3. Faça as seis análises

**Cubra todos os arquivos principais na primeira rodada.** Faça as seis análises em profundidade, de uma vez. Se já há informação suficiente para apontar um problema, apresente-o agora. Há uma exceção para evitar excesso de comentários. Quando um 🔴 ou 🟠 exigir a reestruturação de um bloco, omita os `nit` nas linhas que a correção vai reescrever. Informe essa omissão no resumo.

**Leia agora [`references/review-standards.md`](references/review-standards.md).** Examine os arquivos principais sob seis aspectos.

- **Análise A. Correção e lógica.** Procure condições que deveriam permanecer verdadeiras e foram violadas, falhas sem tratamento que causam perda de dados, atualizações parciais e problemas concretos de concorrência.
- **Análise B. Segurança.** Considere apenas falhas introduzidas pela PR que você consegue identificar como exploráveis com alto grau de confiança. Aplique as listas de exclusões e premissas.
- **Análise C. Estrutura e manutenção.** Investigue a fundo como simplificar o código (code judo), o tamanho dos arquivos, o crescimento de código espaguete, os limites entre componentes e a camada responsável por cada conceito.
- **Análise D. Excessos de código gerado por IA e comentários inúteis.** Procure comentários que repetem o código ou contam o histórico de alterações, docstrings longas demais, código comentado, blocos `try/catch` defensivos em fluxos confiáveis e abstrações criadas para necessidades hipotéticas.
- **Análise E. Afirmações na descrição da PR.** Cada afirmação como "corrige X" ou "melhora Y" precisa de evidência, como teste, reprodução ou medição. Se faltar evidência, transforme a afirmação em pergunta.
- **Análise F. Verificações contornadas, duplicação e gambiarras.** Examine diretivas de supressão, testes ignorados, verificações de tipos e TLS desativadas, código copiado, valores mágicos, pausas usadas para sincronizar operações e soluções provisórias sem identificação. Comece pelas ocorrências da etapa 1 e avalie todas.

Para cada possível achado, registre a afirmação, a gravidade provisória e onde encontrar a evidência. Se puder escolher o modelo por subagente, use modelos leves e rápidos para classificar arquivos, eliminar duplicatas e fazer a triagem da varredura. Reserve o modelo mais capaz para as análises que exigem julgamento e para a verificação. Isso reduz o custo da triagem e o risco de falsos positivos na avaliação.

### Etapa 4. Verifique os achados

Releia o código no local citado e confira cada afirmação. Aplique novamente as listas de exclusão. Descarte o que não puder demonstrar e elimine duplicatas entre as análises. Seja conservador ao definir a gravidade final. Se tiver dúvidas sobre classificar um achado como `blocker`, apresente-o como uma pergunta de nível `should-fix`. Na etapa anterior, o objetivo era encontrar o maior número possível de problemas reais. Agora, o objetivo é publicar apenas o que resiste à verificação.

Siga duas regras ao avaliar as evidências.

- **Reproduza a falha sempre que possível.** Para um 🔴 da análise A ou B que possa ser demonstrado localmente, a evidência mais forte é um teste que falha ou um script curto executado no ambiente de testes do próprio repositório. Nunca faça ataques pela rede nem saia do ambiente isolado da cópia local. Registre o comando e o resultado como evidência `repro`. Se a reprodução era viável e a tentativa não confirmou a falha, descarte o achado, mesmo que a leitura do código sugerisse o contrário.
- **Avalie a validade e o impacto separadamente.** Um problema real de baixo impacto merece um 🟡. Descartar todos os problemas pequenos faz o filtro perder defeitos reais. Descarte por falta de evidência e reduza a gravidade quando o impacto for baixo.

### Etapa 5. Escreva os comentários

**Leia agora [`references/comment-voice.md`](references/comment-voice.md).** Siga essas orientações ao redigir o resumo e cada comentário. Gere o arquivo `findings.json` com a estrutura abaixo. Substitua as reticências pelo conteúdo da revisão. No `TL;DR`, inclua o valor exato de `verdict` (neste exemplo, `SOLICITAR_ALTERAÇÕES`).

```json
{
  "language": "en",
  "round": 1,
  "carryover": {"blocker": 0, "should-fix": 0},
  "verdict": "SOLICITAR_ALTERAÇÕES",
  "summary": "## TL;DR\n...\n## Findings\n...\n## Promote to lint rule\n...\n## Research log\n...\n## Checks run\n...\n## Skipped files\n...",
  "findings": [
    {
      "id": "F1",
      "path": "src/billing/invoice.ts",
      "line": 142,
      "severity": "blocker",
      "body": "🔴 `applyDiscount` divides by `items.length` with no empty-list guard (src/billing/invoice.ts:142)...",
      "evidence": [
        {"type": "internal", "ref": "src/billing/invoice.ts:142"},
        {"type": "external", "ref": "https://official-docs.example/api#behavior"}
      ]
    }
  ]
}
```

O valor padrão de `round` é 1. O campo `carryover` conta os achados de rodadas anteriores que continuam em aberto. Na primeira rodada, as duas contagens são zero. O validador leva esses números em conta para que o veredito reflita o risco que ainda existe, mesmo quando há poucos achados novos. Mantenha cada `id` estável entre rodadas. F1 será sempre F1 na tabela de resolução.

O campo `evidence` aceita três tipos de evidência.

- `internal` indica uma referência `path:line` conferida no código.
- `external` indica a URL HTTPS de uma fonte oficial consultada durante esta revisão.
- `repro` indica o comando local que demonstra a falha. Descreva o resultado observado no corpo do achado.

Comece cada comentário com o emoji da gravidade. Inclua pelo menos uma evidência para cada `blocker` e `should-fix`. Use URLs HTTPS nas evidências externas. Omita `line` em achados `pre-existing`. Inclua as seções `TL;DR` e `Promote to lint rule` no resumo.

### Etapa 6. Valide a revisão

```bash
python3 scripts/review_gate.py findings.json
```

Corrija todas as violações apontadas e execute o comando novamente até obter código de saída 0. O validador aplica regras determinísticas.

### Etapa 7. Publique a revisão

```bash
python3 scripts/post_review.py findings.json
```

O script envia o resumo, o veredito e os comentários nas linhas do código em uma única chamada à API. Ele trata o caso de revisão da própria PR e imprime a URL da revisão. Só associe comentários a linhas que aparecem no diff. Se o GitHub recusar uma posição, consulte os arquivos e as linhas que o script informa na mensagem de erro.

## Modelo de resumo

Escreva o texto no idioma da revisão. Preserve `TL;DR`, o veredito literal e a expressão `lint rule`. A partir da segunda rodada, inclua também `Resolution` ou `Resolução`.

```markdown
## TL;DR
Em uma a três frases, diga o que a PR faz, qual é o veredito e por quê. Escreva o veredito literalmente (APROVAR, COMENTAR ou SOLICITAR_ALTERAÇÕES). O validador exige esse texto.

## Achados
| ID | Gravidade | Local | Resumo |
|---|---|---|---|

## Resolução (a partir da rodada 2)
| ID | Status | Observação |
|---|---|---|
Inclua cada achado anterior com o status resolved (cite o commit), open ou declined-accepted (a justificativa de quem escreveu o código procede). Omita esta seção na rodada 1.

## Promote to lint rule
Liste os achados que podem ser detectados automaticamente, como um padrão proibido, uma convenção de nomes ou uma regra de estilo. Para cada um, indique a regra e descreva em uma linha como automatizar a verificação para reduzir o trabalho nas próximas revisões. Se não houver nenhum, escreva "none".

## Registro da pesquisa
Liste as URLs consultadas na etapa 2, uma por linha, e indique qual afirmação cada fonte sustenta ou refuta. Inclua também as fontes que levaram ao descarte de um possível achado. Isso documenta a verificação e evita repeti-la na rodada seguinte. Se não houver interfaces externas afetadas, escreva "no external surfaces touched".

## Verificações executadas
Informe os resultados da etapa 1 sem interpretar os números. Registre as contagens de testes que passaram, falharam ou foram ignorados, os resultados do lint e da verificação de tipos e o número de ocorrências da varredura.

## Arquivos ignorados
Liste os arquivos mecânicos ou gerados que ficaram fora da revisão.

## Observações menores além do limite
Se atingir o limite, informe quantas ficaram de fora com a frase "N observações menores adicionais não foram publicadas individualmente". Caso contrário, omita a seção.
```

## Como encerrar a revisão

A primeira rodada é exaustiva. Cada rodada seguinte deve ter um escopo menor para que a revisão chegue ao fim.

**A partir da rodada 2, faça apenas duas verificações.**

1. **Confira a resolução de cada achado.** Compare os itens da tabela anterior com os novos commits. Registre se o problema foi corrigido (cite o commit), continua em aberto ou foi contestado por quem escreveu o código. Inclua todos os itens na tabela de resolução. O foco da nova rodada é conferir essa lista.
2. **Procure apenas novos bloqueios.** Examine o diff desde o último commit revisado exclusivamente em busca de 🔴 introduzidos pela própria correção. Nunca acrescente novos 🟠, 🟡 ou 🟣. Se um problema já era visível na rodada 1 e passou despercebido, assuma a falha de revisão e deixe o item de fora. A única exceção é um 🔴 real descoberto tarde, como uma falha de segurança explorável, perda de dados ou erro financeiro. Sempre o registre e indique objetivamente que passou despercebido na rodada 1.

**Achados contestados.** Ao receber uma justificativa, considere que a pessoa conhece o código de perto e pode ter razão. Se o argumento se sustentar do ponto de vista da qualidade do código, registre `declined-accepted` e encerre o assunto de vez. Caso contrário, apresente novas evidências uma única vez. Se o impasse persistir, marque o item como `open`, informe que a discussão seguirá fora da revisão e pare de levantar a mesma questão.

**Limite de rodadas.** Até a terceira rodada, cada achado ainda em aberto deve estar corrigido, convertido de comum acordo em uma issue de acompanhamento ou escalado para fora da thread. Nunca faça uma quarta rodada sobre o mesmo conjunto de achados.

**Critério de aprovação.** Aprove assim que ficar claro que a PR melhora a qualidade geral do código, mesmo que ainda haja imperfeições. Um 🟡 pendente nunca impede APROVAR. Exigir polimento além do que prevê a tabela de gravidade extrapola o escopo da revisão.

O validador aplica a parte automatizável dessas regras. Com `"round": 2` ou mais, só aceita achados novos de nível `blocker`, exige a seção de resolução e exige `carryover` para que as pendências anteriores entrem no cálculo do veredito.

## Exemplos

### Exemplo 1. Revisão de rotina

O pedido é "revise esse PR". A branch tem uma PR aberta com 180 linhas alteradas em TypeScript.

Execute as etapas 0 a 2. Uma dependência mudou de versão, então consulte o histórico de mudanças. Faça as análises em sequência. Depois da verificação, restam um `should-fix` e dois `nit`. Na primeira tentativa, o validador detecta um ponto de exclamação. Remova-o e valide novamente. Com a revisão aprovada pelo validador, publique como COMENTAR.

O resultado é uma única revisão com três comentários nas linhas do código e a URL do histórico de mudanças no registro da pesquisa.

### Exemplo 2. Problema que impede o merge

O pedido é "judge this PR before I merge".

A análise A identifica uma divisão sem proteção em um cálculo financeiro e encontra a entrada que provoca a falha. A verificação confirma o problema em `src/billing/invoice.ts:142`. O veredito é SOLICITAR_ALTERAÇÕES. Como a conta do `gh` é a mesma que abriu a PR, [`post_review.py`](scripts/post_review.py) publica como COMENTAR, mantém SOLICITAR_ALTERAÇÕES no TL;DR e explica o motivo no rodapé.

O comentário fica na linha afetada, com a evidência `file:line` e a correção mais simples, uma cláusula de guarda de três linhas.

### Exemplo 3. Afirmação sem evidência

O pedido é "review this PR". A descrição afirma que a PR corrige uma condição de corrida no pool de workers. Nenhum teste exercita o pool.

A análise E identifica a afirmação. Não há reprodução nem teste; o achado se torna uma pergunta 🟠 que solicita um teste que primeiro falhe e depois passe, e não uma afirmação de que a correção está errada.

### Exemplo 4. Segunda rodada

Depois de enviar as correções, a pessoa pede "julgue de novo".

A etapa 0 encontra a revisão anterior. Na segunda rodada, confira a tabela. O commit `a1b2c3d` corrigiu F1. A justificativa para recusar F2 procede, então registre `declined-accepted`. F3 continua em aberto. Examine o diff desde a última revisão apenas em busca de novos bloqueios. Como não há nenhum, `findings` fica vazio. F3 leva a `"carryover": {"blocker": 1, "should-fix": 0}` e ao veredito SOLICITAR_ALTERAÇÕES.

Faça uma revisão curta, com o TL;DR e a tabela de resolução, sem comentários novos. Mantenha a seção obrigatória `Promote to lint rule` com `none` se estiver vazia.

## Solução de problemas

### Erro HTTP 422 ao enviar a revisão

O erro pode ocorrer ao tentar usar APROVAR ou SOLICITAR_ALTERAÇÕES na própria PR ou ao associar um comentário a uma linha fora do diff.

Para a própria PR, [`post_review.py`](scripts/post_review.py) troca o evento por COMENTAR automaticamente. Se o problema for a posição, mova o comentário para uma linha alterada que apareça no patch. Outra opção é incorporar o apontamento ao resumo e retirar o comentário de linha.

### Falta de autenticação no gh

Não há sessão iniciada com `gh auth login`. Peça à pessoa que execute `gh auth status` e se autentique. Não tente fazer chamadas sem token.

### A branch atual não tem PR

A branch ainda não foi enviada ao remoto ou ninguém abriu a PR. Informe a situação e pare. Abrir PRs está fora do escopo de `build-shibie-review`.

### O validador continua rejeitando o mesmo comentário

Reformular uma frase pode manter o padrão proibido. Exclua a frase que contém a infração. A saída do validador identifica o padrão e a localização exata.
