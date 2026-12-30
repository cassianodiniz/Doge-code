# Formato do documento de design

Carregue este arquivo somente ao escrever `.design/<name>.md`, depois de confirmar o veredito ou registrar uma decisão já tomada. Não o carregue durante a entrevista.

Este arquivo define a estrutura do documento. Consulte “O que entra no documento” em `SKILL.md` para saber onde registrar cada fato, o que merece entrar, quais identificadores usar e quais são os limites de tamanho.

**Os títulos seguem o idioma do documento.** Mantenha o conjunto e a ordem das seções abaixo. Traduza os títulos, mas nunca os identificadores ou os nomes das fatias. O modelo está em português. A tabela após o modelo traz as formas equivalentes em inglês. Para qualquer outro idioma, traduza o mesmo conjunto. O validador reconhece os títulos em inglês e português.

Substitua cada placeholder por um valor concreto ou omita a seção quando ela não se aplicar. Nunca deixe um título seguido de “N/A”.

## Modelo

Escreva `.design/<name>.md`.

````markdown
# <Título>

| | |
|---|---|
| **Status** | <rascunho \| confirmado por <quem, papel>, <data>, em <documento> \| recusado - <motivo>, <quem>, <data> \| substituído por <path>> |
| **Registro oficial** | <somente quando este arquivo não for o registro oficial, indique onde ele fica> |
| **Pronto para planejar?** | <n fatias claras, n com defaults assumidos, n aguardando rfc / spike / design e o que isso bloqueia> |
| **Bloqueia o go-live** | <o que precisa ser resolvido antes do lançamento, mesmo que a implementação já possa começar. Omita esta linha se não houver bloqueio> |
| **Revisão** | <data ou gatilho> - <quem vai conferir, com seu papel> |

**Como ler.** Do Resumo até Em aberto, a equipe encontra o design sobre o qual precisa chegar a um acordo. A seção Fatias mostra como o trabalho se divide. Cada fatia reúne suas regras, seu contrato e os dados relevantes. A spec de cada funcionalidade parte da fatia correspondente e define os demais detalhes com base no código.

## Resumo

<Duas ou três frases que alguém de fora da conversa entenda. Diga o que existe hoje, o que será construído e o que ficará de fora de propósito.>

<Apresente o design em três ou quatro ideias numeradas, uma linha por ideia.>

**O que custaria caro errar** — <a decisão difícil de reverter e o custo de mudá-la depois>.

## Contexto e problema

**Em que ponto o projeto está.** <Em uso regular | ainda sem lançamento | em construção. Explique o que isso significa para o problema.>

**<Título curto para cada fato do problema.>** <Para dor, diga quem sofre o problema, quanto custa hoje em uma unidade relevante para o negócio e o que acontece se nada mudar. Para ausência, diga quem não consegue fazer isso e o que faz no lugar. Para construção, descreva o que essa parte deveria viabilizar, o que fica parado sem ela e por que fazê-la agora em vez de esperar pela próxima parte. Escreva um parágrafo curto com rótulo para cada fato. Não proponha uma solução.>

**O que será reaproveitado.** <Diga qual precedente será seguido e o que ficará de fora, uma frase para cada ponto. Não inclua hashes de commit.>

<### Evidência — somente quando o leitor precisar de mais de um número para confiar no diagnóstico. Apresente os dados de uso em uma tabela com a interpretação e a fonte de cada número. Descreva o que o código faz hoje em uma lista com rótulos. Dê em uma linha o número que mudaria o veredito. Deixe de fora o raciocínio usado para chegar à decisão.>

## Como saberemos que funcionou

| O que acompanhar | Meta | Como medir |
|---|---|---|
| <resultado na mesma unidade do problema> | <valor e prazo> | <evento, coluna ou relatório. Para uma meta ainda sem medição, escreva “ainda não é possível medir” e acrescente uma linha na tabela Em aberto> |

**Sinais de que está dando errado** — <lista curta com os primeiros sinais observáveis>.

## Escopo

**Dentro**

- <o que será contemplado, um item por linha>

**Fora**

| O que fica de fora | Motivo ou onde será tratado |
|---|---|
| <item excluído> | <motivo ou fatia de trabalho responsável por ele> |

**Não muda** — <para evitar buscas desnecessárias, liste os identificadores existentes que o leitor poderia esperar que mudassem, mas que permanecerão iguais>.

## Como funciona

### Visão geral

<Um diagrama do conjunto mostrando quem chama o quê e em que ordem. Use um fluxograma para os componentes ou, se o usuário perceber uma sequência, mostre a jornada como um fluxo de telas. Em seguida, explique as setas em três ou quatro linhas. Para uma jornada, numere os passos abaixo do diagrama, uma linha por passo.>

### <Ciclo de vida — somente quando houver pelo menos três estados ou pelo menos dois processos que gravam no mesmo registro>

<Diagrama de estados do registro central do design e uma linha indicando quais estados determinam acesso, custo ou outra condição relevante para o produto.>

### Modelo de dados

<Diagrama de entidades conferido com o código quando o design relacionar mais de um registro.>

| Registro | Função | Novo? | Detalhes em |
|---|---|---|---|
| `<tabela ou registro>` | <para que serve, em poucas palavras> | <novo \| ganha `<column>` \| já existe> | [<Slice>](#<anchor>) |

### Vocabulário

| Termo | Significado |
|---|---|
| **<termo criado neste documento>** | <uma linha. Inclua apenas termos criados pelo documento ou usados aqui em sentido específico. Explique os termos do produto ou do roadmap na primeira vez que aparecerem no texto e deixe-os fora desta tabela> |

### <Alternativa mais pesada | Alternativa mais leve>

<Descreva a outra solução em uma frase.>

- **Por que não agora** — <a condição que hoje não se verifica>
- **Quando ela vence** — <o que precisaria passar a ser verdade>
- **O que este design não suporta** — <o que exigiria uma reescrita>

## Decisões-chave

<Uma linha explicando que estas decisões são difíceis de reverter e que as fatias as citam pelo código.>

| | Decisão | Fatias afetadas |
|---|---|---|
| D1 | <nome curto da decisão> | <fatia, fatia> |

### D1 — <o mesmo nome curto>

**Regra.** <Descreva em uma ou duas frases a condição que precisa valer sempre. Não detalhe como garanti-la. O registro ou a restrição que a sustenta fica em Dados da fatia correspondente.>

**Consequência.** <O que muda para quem faz a chamada ou para a próxima parte do trabalho.>

**Cuidado.** <Inclua apenas quando o precedente mais óbvio violar a regra. Identifique esse precedente e diga que não deve ser copiado.>

**Alternativa.** <Inclua apenas quando for razoável que o leitor proponha outra opção. Descreva a opção e em que condição ela vence.>

<Cinco a oito decisões. Se precisar de mais, a estrutura geral ainda não está clara. Na maioria das vezes bastam Regra e Consequência. Uma decisão com os quatro rótulos é a exceção.>

## Em aberto

<Uma linha explicando o que exige uma decisão ou ação antes do lançamento. Atribua um responsável a cada item. Os defaults assumidos ficam na própria fatia, fora desta tabela.>

| Item | Situação atual | Bloqueia | Onde |
|---|---|---|---|
| <pergunta ou fato ainda não verificado> | <rfc - sem decisão \| spike \| precisa de design \| citado de memória, sem nova leitura \| aguardando <quem, papel>> | <a spec de <fatia> ou o go-live de <fatia>. Indique todas as fatias afetadas> | [<Slice>](#<anchor>) |

## Fatias

| Fatia | Entrega | Status |
|---|---|---|
| [<Slice>](#<anchor>) | <o que passará a existir quando ela estiver pronta, em uma linha> | clara \| clara — <n> defaults assumidos \| clara — go-live aguarda <pendência> \| bloqueada por <fatia ou pendência> \| rfc \| spike \| design |

**Ordem:** <fatia → fatia → fatia>. <O que pode avançar em paralelo e o que fica bloqueado.>

**Já resolvido pelo código existente** (não gera tarefa)

- <estado da jornada> → <o que já cuida dele>

**Deixado para a spec** — <em uma linha, as convenções que se podem deduzir do repositório e que seguem o padrão de <registro existente>>.

---

### <Nome da fatia — um termo do domínio ou um identificador de código. Nunca improvise um nome com um verbo de ação>

> **Entrega:** <uma frase>.
> **Status:** <status> · **Aplica:** D<n> (<nome curto>), D<n> (<nome curto>) · **Depende de:** <fatias ou nada> · **Telas:** <só para fatias com interface>

**Comportamento**

| Situação | O que acontece | Resposta |
|---|---|---|
| <os estados que merecem uma linha, como a decisão de produto, a condição de corrida e a falha que não pode deixar efeitos residuais> | <o resultado para o produto, incluindo o que é salvo, recusado ou mantido> | <código e, quando o texto expressar uma decisão, a string com o motivo> |

<Em geral, quatro a seis linhas. A validação de entrada e os erros comuns a qualquer API ficam para a spec. Omita a terceira coluna se a fatia não tiver quem faça a chamada.>

**Contrato**

`<METHOD> <path>` `<essencial da requisição>` → `<código>` `<resposta>` — <quem consome>
<Uma linha por endpoint que esta fatia acrescenta ou altera. Em seguida, inclua os contratos que não usam HTTP, como eventos do fornecedor que a aplicação assina, um registro lido por outro canal ou uma interface pública chamada por outro módulo.>

**Dados** <somente se a fatia criar ou alterar um registro>

<O novo registro `<name>` tem a função de <papel>. O registro `<existing record>` ganha `<field>`.>

| Campo ou restrição | Significado |
|---|---|
| `<record.field>` | <somente campos e restrições que expressam uma decisão, como uma restrição de unicidade que garante uma regra de negócio ou um id em que null tem um significado específico> |

<Deixe tipos, nulabilidade e índices para a spec.>

**Eventos** <somente quando a fatia emitir algum evento> — `<event name>` — <o que o evento transporta quando outra equipe for consumi-lo>.

**Fluxo** <somente quando a fatia contiver uma decisão difícil de reverter. Use camadas como participantes e deixe os arquivos de fora. Mostre a recusa, a leitura, a transação e a condição de corrida.>

```mermaid
sequenceDiagram
  participant C as Cliente
  participant S as <Serviço>
  participant DB as Banco
  C->>S: <operação>
  alt <recusa>
    S-->>C: <código> — nada foi lido
  end
  S->>DB: BEGIN · <gravação> · <gravação> · COMMIT
  alt <outra chamada chegou primeiro>
    DB-->>S: <o que perde a corrida>
    S-->>C: <conflito>
  else
    S-->>C: <criado>
  end
```

**Alternativas consideradas**

- <opção> — vence se <condição>. <Inclua apenas alternativas reversíveis que o leitor poderia sugerir. As de reversão cara ficam em Decisões-chave.>

**Em aberto — defaults assumidos** <somente se a fatia tiver algum>

1. <pergunta>. **Default: <default>.** <Motivo em poucas palavras.>

**<RFC | Spike | Precisa de design>** <somente se o status da fatia indicar essa necessidade>

- RFC: <pergunta> - <quem decide> - <o que bloqueia>. Ainda sem decisão. <Direção recomendada, se houver.>
- Spike: <pergunta que só se responde construindo> - <o que muda com cada resposta> - <quando encerrar>
- Design: <tela ou fluxo> - <estados que o desenho precisa contemplar>

---

### <Próxima fatia>

...

## Migração

<Somente quando o produto já estiver em uso. Descreva as linhas existentes, o backfill, a ordem de deploy e o que uma versão antiga do aplicativo cliente mostra até ser atualizada. Para cada passo, use o mecanismo de alteração de dados do repositório e respeite o que ele permite. Verifique se pode rodar uma vez ou várias e se altera o schema ou também os dados. Omita esta seção se o produto estiver em construção.>

## Referências

<### O que aprendemos com quem já fez — somente quando a pesquisa for além da documentação do próprio fornecedor. Use uma tabela com a prática observada, se vamos adotá-la e por quê. Cite a recomendação do fornecedor na decisão que a segue, sem reproduzi-la aqui.>

- <roadmap, registro de decisão, documento de design anterior ou referência externa> — <o que esclarece>. <Sinalize tudo o que foi citado de memória sem nova leitura.>
````

## Correspondência dos títulos e rótulos

| English | Português |
| --- | --- |
| Status · Record · Ready to plan? · Blocks go-live · Review | Status · Registro oficial · Pronto para planejar? · Bloqueia o go-live · Revisão |
| draft · confirmed by · declined · superseded by | rascunho · confirmado por · recusado · substituído por |
| How to read | Como ler |
| Summary | Resumo |
| Context and problem | Contexto e problema |
| Evidence | Evidência |
| How we will know it worked | Como saberemos que funcionou |
| Scope · In · Out · Unchanged | Escopo · Dentro · Fora · Não muda |
| How it works · Overview · Lifecycle · Data model · Vocabulary | Como funciona · Visão geral · Ciclo de vida · Modelo de dados · Vocabulário |
| Heavier alternative · Lighter alternative | Alternativa mais pesada · Alternativa mais leve |
| Key decisions · Rule · Consequence · Careful · Alternative | Decisões-chave · Regra · Consequência · Cuidado · Alternativa |
| Open | Em aberto |
| Slices · Order · Already handled by existing code · Left to the spec | Fatias · Ordem · Já resolvido pelo código existente · Deixado para a spec |
| Delivers · Status · Applies · Depends on · Screens | Entrega · Status · Aplica · Depende de · Telas |
| Behaviour · Contract · Data · Events · Flow | Comportamento · Contrato · Dados · Eventos · Fluxo |
| Alternatives considered · Open — defaults taken | Alternativas consideradas · Em aberto — defaults assumidos |
| Migration · References · What others learned | Migração · Referências · O que aprendemos com quem já fez |
| clear · blocked by · defaults taken · go-live waits on | clara · bloqueada por · defaults assumidos · go-live aguarda |

Não traduza os nomes das fatias. São termos do domínio ou identificadores do código.

## Notas sobre as seções

Estas notas esclarecem apenas o que o modelo não mostra por si só.

**Seções obrigatórias.** Quando o veredito for construir, inclua sempre o cabeçalho, Resumo, Contexto e problema, Como saberemos que funcionou, Escopo, Como funciona com a subseção Visão geral, Decisões-chave e Fatias. Quando a proposta for recusada ou adiada, inclua apenas o cabeçalho, Resumo, Contexto e problema e Escopo. Registre em Escopo o que precisaria mudar para reabrir a decisão.

**Cabeçalho.** É o único lugar em que aparece o veredito. Em “Pronto para planejar?”, informe a quantidade de fatias por status e o que as demais aguardam. Não responda “sim” enquanto uma questão em aberto bloquear a primeira fatia.

**Como saberemos que funcionou.** Mantenha a forma de medição ao lado de cada meta. Se ainda não for possível medir, indique isso na célula correspondente e acrescente uma linha na tabela Em aberto. Quando ninguém tiver definido o que seria sucesso, declare isso em uma linha na seção e indique na tabela Em aberto quem precisa decidir.

**Escopo.** Em **Fora**, identifique o que não será construído. Em **Não muda**, identifique o que permanecerá intacto. As duas partes evitam que a spec invente tarefas.

**Vocabulário.** Inclua apenas termos criados neste documento ou usados em sentido específico. Explique os termos do produto ou do roadmap em poucas palavras na primeira vez que aparecerem. Se usar uma numeração externa, indique em uma linha onde fica a lista correspondente.

**Jornada.** Não crie uma seção própria. Se o trabalho envolver uma sequência visível ao usuário, mostre o fluxo na Visão geral e descreva cada passo em uma linha. Registre os estados nas tabelas de comportamento das fatias.

**Em aberto.** Deixe os defaults assumidos fora desta tabela. Na coluna Bloqueia, identifique todas as fatias afetadas e diferencie o que impede escrever a spec do que impede apenas o go-live. Se a spec estiver bloqueada, use `bloqueada por` (`blocked by`) no status da fatia. Se apenas o lançamento depender de uma pendência, mantenha `clara` (`clear`) e diga o que o go-live aguarda.

**Referências.** Faça uma lista curta e indique o que cada fonte esclarece. Inclua links para os outros documentos sem copiar suas tabelas. Para cada página de fornecedor em que uma decisão se apoie, inclua o link e a data da consulta.

**Antes da entrega**, execute `scripts/validate_design.py` no arquivo e siga as instruções de “Antes da entrega” em `SKILL.md`.
