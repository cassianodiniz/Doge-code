# Plano

O único artefato que um humano lê para entender o trabalho e se opor a ele, antes de qualquer código. São duas metades: o que precisa ser verdade e, depois, o que está sendo construído. Elas dividem um arquivo porque são uma única revisão. Quem constrói e quem revisa comparam o trabalho com este arquivo, então o que ele deixa de fora não chega a ninguém: as perguntas feitas aqui decidem mais do resultado do que qualquer coisa depois.

Pule este arquivo quando a mudança ficar abaixo de três arquivos, aproximadamente, e não tiver porta de mão única (SKILL.md, Artefatos).

## Antes de perguntar qualquer coisa

- Leia `## Decisions` em `.specs/STATE.md`. Todo `AD-NNN` com status `active` restringe a forma da solução: adeque-se, ou acrescente uma entrada que o substitua e diga por quê.
- Abra todas as fontes vinculantes por inteiro (cada captura, frame e estado) antes do primeiro critério.

Fatos você procura; decisões você pergunta. Pergunte apenas o que é do usuário: escopo, prioridade, comportamento do produto, o que se ganha e se perde ao escolher entre alternativas.

Uma aposta de arquitetura em aberto (job ou ciclo da requisição, qual de duas arquiteturas) é resolvida antes, em um ADR, RFC ou spike, com o link. Este arquivo registra a forma que venceu.

# O que precisa ser verdade

## Recupere o problema

Escreva o problema no presente, sem nenhuma solução dentro dele: o que é verdade hoje e não deveria ser, quem paga por isso e quanto custa. "Não temos integração com o Stripe" é a ausência de uma resposta; "quem avalia o produto precisa cadastrar um cartão antes" é um problema do qual alguém pode discordar. Copie literalmente a evidência que a fonte dá ou diga que ela não dá nenhuma.

Feche a seção com o que muda para um usuário quando isto for entregue. Essa linha é o objetivo contra o qual a construção e a revisão são medidas.

## Como perguntar

Uma zona cinzenta é uma decisão que é do usuário, tem mais de uma resposta defensável e não é resolvida pelo código. Qualquer outra coisa é uma premissa: você a declara e segue em frente.

Pergunte todas as zonas cinzentas antes de apresentar o plano, até que os requisitos não deixem nenhuma decisão de produto para quem constrói. Uma zona cinzenta não vira linha de `Assumptions` para evitar uma pergunta.

- "Você decide" é uma resposta: registre em `Assumptions` com `Confirmed? y` e a justificativa `user delegated`. Escreva `user delegated` só quando o usuário disse isso na conversa.
- Perguntar esclarece como fazer, não se uma capacidade nova deve entrar. Uma capacidade nova que aparecer vai para `Out of scope`, com o motivo.
- Remover, renomear ou mudar algo que uma fonte vinculante desenha é decisão do usuário. Pergunte como questão `blocks`, com a sua recomendação, mesmo quando o sistema não tem aquele conceito. Isso nunca se resolve só com uma linha de `Out of scope`. A resposta vira um `AD-NNN` em `.specs/STATE.md`, cuja coluna Rationale transcreve literalmente a pergunta e a opção escolhida. Cada afastamento que ela aprova entra em `## Differences from the source`, citando esse id.

Uma premissa entra em `## Assumptions` com o seu padrão, a justificativa e `Confirmed? n`. Escreva só `y` ou `n`, nunca "sim" ou "não". `y` significa que um humano disse, então cada `y` precisa estar amparado por uma resposta transcrita literalmente em `## Answers`. Uma linha `n` é uma pergunta ainda não feita: cite-a na linha `**Open questions:**` e pergunte-a na mensagem que apresenta o plano, com o seu padrão como recomendação. O usuário aprova o que lhe foi perguntado, não uma linha pela qual ele passou rolando a tela. Nenhuma linha `n` sobrevive à aprovação: cada uma vira `y`, respondida ou delegada, ou vai para `Out of scope`.

Cada resposta entra no plano no mesmo turno em que chega, duas vezes: as palavras do usuário, literais, em `## Answers`; e o que elas mudam, que é um critério, uma linha de `Assumptions` com `y` ou um `AD-NNN`. Ligue cada parte de uma resposta (uma regra, um código, uma recusa, um valor) a um critério e cite esse critério na linha dela em `## Answers`. Uma parte sem critério é uma lacuna, nunca um resumo. O revisor lê as citações, não a sua leitura delas. Uma compactação preserva o arquivo, não o chat.

**Pergunte o que nunca pode acontecer.** Uma vez por plano, antes dos critérios, pergunte "o que nunca pode acontecer?", com a sua própria lista como recomendação: dano a um usuário (um e-mail que ele não deveria receber, um acesso que não deveria ter, dados perdidos), ao negócio (uma cobrança, um token de que outro job precisa, um bloqueio pelo fornecedor) ou a um terceiro. Cada item é uma linha de `## Must never` com o mecanismo que o impede (uma verificação na camada testada, uma restrição ou uma porta de `Landing`) e com o critério cujo teste falha se o mecanismo sumir. Um dano sem mecanismo é uma pergunta, não uma linha. Use `None - user: "<palavras do usuário>"` só quando o usuário disse que nada pode dar errado.

## Verifique o comportamento dos sistemas externos

Um plano que chama um terceiro depende de como esse terceiro se comporta, e um comportamento que ninguém conferiu é o que uma revisão encontra por último. Liste em `## External behavior` cada comportamento do qual o plano depende:

- o que uma chamada faz e o que ela faz além disso: um e-mail, uma notificação, um acesso concedido, um registro criado em outro lugar;
- o que uma leitura esconde ou deixa em outra página;
- o que acontece com uma repetição, uma nova tentativa ou uma chamada sobre um registro removido;
- o limite de requisições e quem mais gasta o token.

Cada linha diz como se sabe aquilo:

| Verified by | Significa |
| --- | --- |
| `sandbox` | você fez a chamada em um sandbox e viu o resultado; ponha a data |
| `test` | um teste do repositório exercita o comportamento real (modo de teste do fornecedor, teste de contrato) |
| `production` | uma observação somente leitura de dados de produção; ponha a data |
| `doc` | a referência do fornecedor diz; ponha o link |
| `vendor support` | o fornecedor confirmou por escrito. Transcreva o trecho exato da resposta |
| `assumed` | ninguém conferiu |

Uma documentação ou uma resposta do suporte cobre o que o fornecedor promete; o que uma chamada faz além disso se vê em um sandbox. Uma linha `assumed` é resolvida antes de o plano ser apresentado: um spike (a chamada no sandbox, um script descartável) a transforma em `sandbox`. Quando você não consegue rodar um, ela é uma pergunta em aberto marcada `blocks`, e o plano espera por ela. `None - <por que nenhum terceiro é tocado>` é uma resposta completa.

## Percorra as superfícies

Cada tipo de superfície traz as mesmas decisões todas as vezes. Percorra a linha de cada superfície que esta funcionalidade expõe; cada item vira um critério, um comportamento existente que você cita, ou nada a decidir. Não há tabela para isto no plano.

| Superfície | As decisões que ela sempre tem |
| --- | --- |
| uma tela ou view | estados vazio, carregando, erro e sem autorização; ordem do conteúdo; as larguras de janela em que precisa funcionar (os tamanhos das capturas, ou perguntadas quando nenhuma captura resolve); o que uma lista longa ou uma tabela larga faz: o que rola e o que continua à vista; o que uma ação destrutiva confirma; o que cada controle faz quando usado: quem age, qual controle, o que a página mostra depois |
| uma API ou um webhook | formato da resposta, formato do erro com os códigos, quem pode chamar, versionamento, comportamento no limite de requisições |
| um comando ou uma tarefa agendada | formato da saída, cada flag e o padrão dela, códigos de saída, o que imprime quando falha no meio; como é parado no meio da execução e o que isso deixa; os recursos compartilhados que pode esgotar (um token de API, um limite de requisições, uma fila, um pool) e quem mais os gasta; o que uma nova execução ou um reinício depois de uma execução parcial faz pela segunda vez; duas cópias rodando ao mesmo tempo; o volume da primeira execução (o acumulado que ela varre no primeiro dia) e quem o recebe |
| uma escrita em sistema de terceiro | o que mais a chamada faz (e-mails, notificações, acesso concedido); o que uma repetição faz; o que as leituras do fornecedor escondem depois; em que estado o registro fica quando o fornecedor ou uma pessoa o muda mais tarde; cada item é uma linha de `## External behavior` |
| um documento ou texto | estrutura, tom, profundidade, o que o leitor faz em seguida |
| uma coleção sendo organizada | agrupamento, nomes, ordem, duplicatas, a exceção que não se encaixa |

As duas que se escondem melhor são o formato do erro (decidido por quem escreve o primeiro handler) e o estado vazio (invisível até uma conta nova abrir a página). Estado, persistência e contratos vão em `Shape`, `Surface` e `Landing`, não nesta lista.

## Escreva os critérios em EARS

As palavras-chave (`WHEN`, `THEN`, `SHALL`, `IF`, `WHILE`, `WHERE`) ficam em inglês. Em um critério de tela, mantenha também `SHALL show`, `display`, `render` ou `hide`: é assim que os scripts o reconhecem.

| Padrão | Template | Use para |
| --- | --- | --- |
| Ubiquitous | The [system] SHALL [response] | invariantes sempre ativas |
| Event-driven | WHEN [trigger] THEN the [system] SHALL [response] | resposta a um gatilho pontual |
| State-driven | WHILE [state] the [system] SHALL [response] | comportamento que vale durante um estado |
| Optional-feature | WHERE [feature is present] the [system] SHALL [response] | comportamento atrás de uma flag |
| Unwanted-behaviour | IF [condition] THEN the [system] SHALL [response] | erros, entrada inválida, timeouts |
| Complex | WHILE [state], WHEN [trigger] the [system] SHALL [response] | combinações |

Um requisito por critério, com um valor concreto (um código de status, um campo, um limite), nunca "rapidamente" ou "corretamente". Casos extremos são critérios, em geral IF/THEN.

**Todo controle exige um gesto.** Cada controle que esta funcionalidade põe na frente de um usuário precisa de um critério que diga quem age, qual controle e o que a página mostra depois. Um print mostra o botão, nunca o que ele faz. Descreva o uso como ele acontece de verdade: vários arquivos onde vários são permitidos, editar o que existe e não só criar.

**Uma tela com fonte vinculante aponta para ela.** Cada tela ou estado que a fonte desenha ganha um critério que cita o gesto que leva até ele e os arquivos de captura: a imagem e, quando houver, a captura estrutural ao lado dela:

```
27. WHEN bob uses "Add cover" THEN the system SHALL show the dialog in
    `.specs/features/<f>/captures/cover.png` (`.specs/features/<f>/captures/cover.aria.yml`)
```

Quem constrói reproduz a composição e a aparência da imagem. Não redigite a tela em critérios; acrescente critérios só para o que a fonte não consegue mostrar: o que um controle faz, estados que ninguém capturou, as regras por trás de um formulário. Os rótulos e as frases que uma captura desenha são copiados dela, caractere por caractere, tanto nos critérios quanto em `Assumptions`; um estado que a captura não desenha reaproveita esses textos, não uma paráfrase.

Os dados de exemplo da captura (nomes, quantidades, datas) não são transcritos: quem constrói os recria com a captura aberta. Se o app rodando deve conter esses dados na entrega, para o usuário conseguir abrir os estados capturados, é decisão do usuário: pergunte. Uma fonte vinculante também é a medida do escopo: construa o que ela desenha, menos o que `## Differences from the source` lista.

**Uma captura mostra a área visível (viewport), não o pedido inteiro.** Leia cada frase do pedido contra as capturas. Uma coluna além da borda direita, uma linha abaixo da parte visível, um estado que nenhuma captura desenha e um total que o pedido cita e o frame corta continuam fazendo parte do pedido. Dê a cada um desses itens um critério ou uma pergunta. Para uma tela, o critério diz o que o usuário vê, não só o que uma resposta carrega: um valor calculado e usado na ordenação, mas nunca mostrado, é um requisito que se perdeu.

**Quais referências vinculam.** Uma captura, um print, um frame de design ou um site no ar que vem com o pedido vincula: é o resultado que o usuário espera, e ele não precisa dizer isso. A referência só é `non-binding` quando o usuário a chamou de inspiração (um mood board, "algo como X", um produto citado pela sensação que passa), e a linha dela em `Sources` reproduz literalmente as palavras do usuário: `non-binding - user: "<palavras do usuário>"`. Algo que a fonte desenha e o modelo armazenado não comporta, como um código ou um campo, é um afastamento a perguntar como descrito acima, nunca um motivo para tornar a fonte não vinculante.

Uma fonte vinculante vive em arquivos. Exporte cada frame ou estado, inclusive os abertos, para `.specs/features/<f>/captures/`, com a estrutura ao lado quando a ferramenta a fornece. Mantenha o link em `Sources`, com a data, e peça os arquivos como pergunta `blocks` quando não conseguir acessá-la. A linha de cada captura em `Sources` mostra a imagem, `![<nome>](captures/<arquivo>)`, para que quem aprova o plano veja a tela ao lado dos critérios.

**Uma tela sem referência ganha resultados, não layout.** Diga o que um usuário consegue ver e fazer, nunca onde as coisas ficam. O layout é decisão de quem constrói, dentro do design system.

**Um critério de backend é uma regra com exemplos embaixo.** Um dos exemplos é o caso forte: o limite, ou a entrada em que uma implementação ajustada à amostra óbvia quebra.

```
12. IF a coupon has expired THEN checkout SHALL reject it with 422 `coupon_expired`
    - expired yesterday → 422; expires today at 23:59 → accepted; no expiry date → accepted
```

**Uma única execução do teste precisa bastar para decidir o critério.** Um percentil, uma média ou um uptime é uma meta de serviço, não um critério. Separe: o comportamento é o critério, a meta vai para a observabilidade.

**Uma garantia de que algo não vai acontecer precisa de um mecanismo.** "Uma nova tentativa não cria uma segunda assinatura" aponta para o código que a impõe, ou vira uma porta de `Landing`, e é uma linha de `## Must never`. Sem mecanismo, é uma pergunta.

# O que está sendo construído

Três seções, cada uma com uma regra sobre o que fica de fora. Não inclua catálogo de componentes, colunas nem tipos. Isso é reversível e se resolve no diff.

## Shape: o caminho e o que ele afeta

Abra com uma frase sobre o que isto reaproveita em vez de duplicar, e uma sobre onde rodam as regras que mudam um resultado: em uma camada que os testes do repositório alcançam, como diz o `AGENTS.md` ou a documentação de testes dele. Filtrar, buscar, ordenar e contar decidem o que um usuário vê; portanto, também são regras, não apresentação.

**O caminho.** Uma linha numerada por passo (hop): o que entra, qual módulo atravessa, o que ele repassa, o que é persistido ou sai no fim. Cite apenas módulos que existem hoje, marcados `(exists)`, ou que uma porta de `Landing` cria, marcados `(door <n>)`. Um módulo novo sem porta é `(new)`, e quem constrói decide onde ele fica. `single module - <name>` é uma resposta completa.

**O desenho.** Quem aprova o plano lê um desenho antes de uma lista, então desenhe o caminho em mermaid: um `sequenceDiagram` para uma requisição e a resposta dela; um `flowchart` quando o fluxo se ramifica, distribui o trabalho entre vários destinos (fan-out) ou o repassa a uma fila ou a um job. Numere cada seta ou nó com a linha correspondente da lista e cite os mesmos módulos nos dois: a lista diz o que cada passo decide, o desenho mostra a forma. Os dois continuam verdadeiros durante a construção.

**Os dados.** Um `erDiagram` das entidades que isto lê ou grava e de como elas se relacionam, depois uma linha `New: <entidades e relações que isto acrescenta>` (`New: nothing - read only` é uma resposta completa). Sem blocos de atributos. Use `Data: none - <por quê>` quando nada armazenado é tocado.

**Estados**, quando uma entidade ou uma tela passa por estados: um `stateDiagram-v2` com cada transição e o que a dispara. Uma transição que falta aparece em um desenho e se esconde em uma lista de critérios. Uma entidade que a funcionalidade lê e não possui (uma filiação, uma presença, uma assinatura que um terceiro guarda) também é desenhada quando a funcionalidade decide com base no estado dela: todos os estados em que o dono pode colocá-la, inclusive os que a API dele esconde, e as transições que outra pessoa dispara (removida, recolocada, cancelada, reembolsada). Quando há linhas em `## External behavior` e nada que passe por estados, escreva `States: none - <por quê>`.

**Changes underneath.** Uma tabela do que já existe e muda: um termo do domínio que muda de significado (diga que código decide com base nele hoje), dados armazenados (backfill, migrar na leitura ou nada) e cada leitor que vai ver os dados novos. Cada leitor citado ganha um critério ou uma linha em `Out of scope`. Código que isto muda e que outra coisa chama (um método, uma classe, um schema, um serializer, um argumento de job) é uma linha `shared code`: faça grep dele e cite todos os chamadores; cada chamador ganha um critério ou uma linha em `Out of scope`. `none - nothing existing changes` é uma resposta completa; uma linha que falta é um grep que ninguém rodou.

Quando os dados armazenados mudam, o `erDiagram` também leva as restrições de mão única que `Landing` definiu.

## Surface: a assinatura

Inclua somente as rotas que a funcionalidade acrescenta ou cuja assinatura muda. Para cada uma, indique a rota, o que entra, o que sai, os status e quem pode chamar. Inclua o status que a rota devolve a quem não tem permissão (redirecionamento, 401, 403 ou 404). `Who: anyone` dispensa apenas o status de acesso negado. Nada de números de critério ou de check aqui. `None - nothing consumed outside` é uma resposta completa.

## Landing: as portas de mão única

Uma porta é de mão única quando voltar atrás custa mais que uma refatoração: um schema persistido, um contrato que alguém consome, uma dependência nova, um backfill, um padrão que o código ainda não tem. Cada linha dá a forma literal que a próxima pessoa copia e a alternativa rejeitada, com a propriedade que a desqualificou. Escopo e regras sem mecanismo persistido não são portas. Largura de identificador, unicidade, nulabilidade em uma tabela já populada e um campo ao qual um consumidor se prende são portas. `None - <por que nada aqui é de mão única>` é uma resposta completa. Uma porta que vai além desta funcionalidade também entra em `## Decisions` de `.specs/STATE.md` ([memory.md](memory.md)).

# Antes de apresentar

```bash
python3 <skill-dir>/scripts/validate_plan.py <feature>
```

Ele confere a estrutura. O que ele não vê continua sendo seu: um passo marcado `(exists)` só se sustenta se aquele módulo já faz o que os critérios lhe atribuem. E leia o pedido de novo, uma frase por vez: cada uma cai em um critério, em uma linha de `Out of scope` ou em uma pergunta em aberto. Uma frase que não cai em lugar nenhum é o requisito que se perde, e ninguém depois daqui lê o pedido de novo.

Toda decisão não resolvida é um critério, uma linha de `Assumptions` ou uma pergunta em aberto marcada `blocks`, `blocks go-live` ou `open`.

## Tente quebrar o plano

Um plano com escrita em sistema de terceiro ou com uma porta de `Landing` passa por uma tentativa de quebra antes que um humano o leia. O autor não consegue ver a lacuna que deixou, e um leitor que a encontra depois da aprovação custa uma construção. Inicie um subagente novo (nunca você mesmo, nunca um de uma rodada anterior) com o prompt abaixo, preenchido e sem nada seu acrescentado.

```
Tente QUEBRAR o plano de uma funcionalidade antes que ela seja construída. Outra pessoa o escreveu
para <caminho do repositório> (branch <branch>); ele não está aprovado. O pedido do usuário está
citado no fim, e o plano é .specs/features/<feature>/plan.md. Leia os dois, e o código que o plano
cita.

Descubra como, construído exatamente como está escrito, ele prejudicaria um usuário, o negócio ou um
terceiro, ou deixaria de entregar o que o pedido pede. Olhe com mais rigor onde os planos costumam
dar errado:
- um comportamento de terceiro do qual o plano depende e que ninguém verificou, ou que muda em um
  estado que o plano não considerou;
- um dano que `## Must never` não lista, ou um mecanismo ali que não se sustenta em todos os
  caminhos;
- a execução: parada no meio, reiniciada, duas cópias ao mesmo tempo, o volume da primeira execução,
  um token ou limite de requisições compartilhado que ela pode esgotar;
- um estado de uma entidade externa que ele lê e que o plano não desenha: removida, recolocada,
  cancelada, escondida da API;
- código existente que o plano muda e um chamador que ele não cita.

Devolva APENAS achados críticos (dano a um usuário, dados perdidos, acesso concedido ou removido por
engano, uma porta de mão única fechada do jeito errado, o pedido não entregue) ou de alto impacto (um
resultado que o plano promete e que falha em um caso plausível). Nada de detalhes menores, de estilo,
de "acrescente testes" ou de repetir o plano. Para cada um: o cenário passo a passo, a linha do plano
que ele quebra e a evidência, que é arquivo:linha, a documentação ou o que você rodou. "Nada crítico"
é uma resposta válida.

Não mude nada: nenhum arquivo, nenhum commit, nenhuma escrita em sistema externo. Responda com
`critical: <n>, high: <n>` na primeira linha e, depois, os achados.

O pedido do usuário:
<texto literal>
```

Cada achado crítico muda o plano (um critério, uma linha de `Must never`, uma linha de `External behavior`, uma porta) ou vira uma pergunta para o usuário, feita com as outras. Um achado alto faz o mesmo, ou fica com o seu motivo na linha da rodada. Rode `validate_plan.py` de novo. Registre a rodada assim que ela voltar:

`**Break the plan:** round 1 - critical: 2 - <uma linha para cada, e o que mudou>`

É uma rodada, antes de as perguntas serem feitas, e nenhuma segunda: o que ela deixa em aberto vai para o usuário como pergunta, com as outras. Sem escrita em terceiro e sem porta, a linha fica `not owed - <por quê>`. Isto não é a revisão: ela ainda roda depois da construção ([review.md](review.md)).

## Template: `.specs/features/<feature>/plan.md`

Os títulos, os cabeçalhos de tabela, os rótulos em negrito e os valores fixos ficam em inglês, porque o script os procura. Os textos entre `< >` dizem o que preencher.

````markdown
# <Feature>

**Approved**: <escrito quando o usuário aprova - YYYY-MM-DD - user: "palavras do usuário">
**Settled mid-build:** <o que o usuário define durante a construção, nas palavras dele; ou none>
**Review:** <escrito quando a revisão é enviada - sent at <hash curto do HEAD>>
**Fix pass:** <escrito quando a passada de correção é feita - done - <o que mudou, ou no changes needed>>
**Break the plan:** <escrito quando a rodada volta - round 1 - critical: <n> - <o que mudou>; ou not owed - <por quê>>

## Problem

<No presente, sem solução dentro: o que é verdade hoje, quem paga, quanto custa. A evidência que a fonte dá, ou uma nota de que ela não dá nenhuma.>

<O que muda para um usuário quando isto for entregue.>

## Must never

| Must never | Mechanism | Criterion |
| --- | --- | --- |
| <o dano, como o usuário o disse> | <a verificação, a restrição ou a porta que o impede> | <o critério cujo teste falha sem ela> |

## External behavior

| Behavior relied on | Verified by | Evidence |
| --- | --- | --- |
| <o que o terceiro faz, ou faz além disso> | <sandbox / test / production / doc / vendor support / assumed> | <a data e o que rodou, o link, a citação; para assumed, a pergunta `blocks`> |

## Shape

<Uma frase: o que isto reaproveita em vez de duplicar. Uma frase: onde rodam as regras que mudam um resultado, em uma camada que os testes do repositório alcançam.>

1. <o que entra> -> `<Module>` (exists) - <o que faz, o que repassa>
2. `<Module>` (exists) - <o que faz>, persiste `<Entity>` (door <n>)
3. `<Module>` (new) - <o que decide>
4. out: `<response>`, e `<Module>` (exists) lê `<field>` na próxima requisição

```mermaid
sequenceDiagram
    participant A as <Module>
    participant B as <Module>
    A->>B: 1. <o que entra>
    B-->>A: 4. <response>
```

**Changes underneath**

| Front | What changes |
| --- | --- |
| domain | `<Name>` significava <x>, agora significa <y> - <que código decide com base nele hoje> |
| stored data | <backfill agora / migrar na leitura / nada a migrar> |
| readers | <a tela ou o job que mostra os dados novos> |
| shared code | `<Class#method>` <o que muda> - chamadores (`grep -rn "<name>"`): `<path>`, `<path>`; ou none - nothing existing changes |

```mermaid
erDiagram
    <Entity> ||--o{ <Entity> : "<verb>"
```

New: <entidades e relações que isto acrescenta, ou `nothing - read only`>. One-way constraints: <field> unique (door <n>).

<Quando algo passa por estados, inclusive uma entidade externa que isto lê; ou `States: none - <por quê>`:>

```mermaid
stateDiagram-v2
    [*] --> <State>
    <State> --> <State> : <trigger>
```

## Surface

| Route | In | Out | Status | Who |
| --- | --- | --- | --- | --- |
| `<METHOD> /<path>` | `<field>` | `<field>` | `<code>`, `<denied code>` | <quem pode chamar, e o que os demais recebem> |

## Landing

| One-way door | Literal shape | Alternative rejected |
| --- | --- | --- |
| <o quê> | <o literal que um leitor copia> | <a opção, e a propriedade que a desqualificou> |

- Nothing else in this change is hard to reverse

## Criteria

### S1: <fatia - o resultado que alguém consegue observar> (P1)

<Uma linha: o resultado que esta fatia é.>

**Acceptance Criteria**

1. WHEN <gatilho> THEN the system SHALL <resultado observável com o valor concreto>
2. IF <condição indesejada> THEN the system SHALL <resposta>
   - <exemplo> → <resultado>; <o caso forte> → <resultado>
3. WHEN <quem> <gesto> THEN the system SHALL show the <tela> in `<imagem>` (`<captura estrutural>`)

## Out of scope

| Excluded | Why |
| --- | --- |
| <capacidade> | <motivo> |

## Assumptions

| Assumption | Chosen default | Rationale | Confirmed? |
| --- | --- | --- | --- |
| <ambiguidade> | <o que vamos fazer> | <por quê> | y/n |

**Open questions:** none - all resolved or logged above.

## Answers

- Q<n> <a pergunta, em poucas palavras>: "<a resposta do usuário, literal>" - criteria <n, n> / AD-NNN / Assumptions / Out of scope
<ou: none - no question was asked>

## Differences from the source

<Só quando uma fonte vincula. Cada ponto em que o produto se afasta do que a fonte desenha, cada um aprovado pelo usuário.>

| Source shows | Product shows | Confirmed |
| --- | --- | --- |
| <rótulo, controle ou estado na captura> | <o que o produto mostra no lugar, ou nada> | y - <o AD-NNN que guarda a pergunta e a resposta> |

<Ou:> None - the product matches the source

## Sources

- <ticket ou design vinculante> - binding - <o que ele define>
- ![<captura>](captures/<captura>.png) - binding - <o que ela desenha>
- <o que o usuário chamou de inspiração> - non-binding - user: "<palavras do usuário>" - <o que isso informa>
````

## Depois, confirme

Apresente o plano e pare: esta é a única parada padrão para um humano. Cite o `Shape`, qualquer porta de `Landing` com uma alternativa ainda viva, tudo o que muda dados existentes ou um contrato consumido, e o que a rodada de quebra mudou.

Respostas às suas perguntas não são a aprovação. Elas mudam o plano: escreva-as nele, apresente o plano que as contém e pare de novo. Não se ofereça para começar a construir quando elas chegarem e nunca as cite na linha `**Approved**:`. Quando o usuário aprovar, escreva `**Approved**: <YYYY-MM-DD> - user: "<palavras do usuário>"` abaixo do título. Uma aprovação que o usuário não deu nunca é escrita, e nada é construído sem ela. Depois, continue em [build.md](build.md).

## Notas

- Uma fatia é um resultado que um usuário consegue observar, cortado por todas as camadas de que precisa (rota, regra, testes, tela), e a construção as segue em ordem, cada uma com seu commit. "A API" ou "a tela" é uma camada, não uma fatia. A S1 é o caminho mais fino que um usuário consegue percorrer de ponta a ponta; as próximas fatias o alargam. P1 também é uma fatia vertical. A prioridade ordena o trabalho e nunca diminui a revisão.
- Um critério para o qual você não consegue imaginar um teste não está pronto.
