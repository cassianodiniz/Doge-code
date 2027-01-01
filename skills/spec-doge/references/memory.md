# Memória

As decisões que restringem funcionalidades futuras sobrevivem à sessão em `.specs/STATE.md`. O ponto em que uma funcionalidade parou está nas linhas do `plan.md` dela e no git.

## `.specs/STATE.md`

```markdown
# Project state

## Decisions

| ID | Decision | Rationale | Status | Date |
| --- | --- | --- | --- | --- |
| AD-001 | O recebimento de webhook é idempotente pelo id de entrega do provedor | reenvios são rotina e é barato eliminar duplicatas na borda | active | 2026-02-14 |
| AD-002 | Dinheiro é guardado em centavos inteiros | substituída por AD-007 | superseded by AD-007 | 2026-03-02 |
```

Edite apenas o corpo de `## Decisions`; sobrescrever o arquivo perde o registro. Onde o repositório já mantém ADRs ou um registro de decisões, acrescente lá e não comece um segundo.

Uma decisão pertence a este arquivo quando uma funcionalidade futura precisa se adequar a ela: uma convenção, um padrão, uma restrição. Escreva-a quando a escolha é feita. Uma resposta que se afasta de uma fonte vinculante também é uma decisão: a coluna Decision diz o que o produto mostra no lugar, a coluna Rationale transcreve literalmente a pergunta e a opção escolhida, e as linhas de `## Differences from the source` do plano citam o id. Uma porta de `Landing` que vai além da funcionalidade ganha uma linha em cada lugar: a forma em `Landing`, a restrição aqui.

Todo `AD-NNN` com status `active` restringe o trabalho. Adeque-se, ou acrescente uma entrada que o substitua (mude o status da linha antiga para `superseded by AD-NNN`) e diga por quê.

## Retomar o trabalho: sessão nova ou depois de uma compactação

Uma compactação é uma retomada: o resumo guarda a tarefa e perde as regras. Releia o `SKILL.md` e a referência da fase que os arquivos mostram, depois `.specs/STATE.md` e o `plan.md` da funcionalidade, e concilie tudo com o git: os commits são fato; uma nota escrita antes de uma queda é intenção. Depois de uma compactação no meio da execução, continue quando os arquivos e o git concordam e pare apenas em caso de conflito. Em uma sessão nova, proponha o próximo passo antes de escrever código.

Onde os arquivos colocam você (vale a primeira linha verdadeira):

| Os arquivos mostram | Próximo passo |
| --- | --- |
| `plan.md` cuja linha `**Approved**:` ainda não tem data e citação | o plano: as perguntas em aberto ainda são do usuário; apresente-o e pare |
| `**Review:**` ainda sem `sent at <hash>` | Construção: a primeira fatia que nenhuma mensagem de commit cita; as mudanças sem commit na árvore pertencem a ela, então leia-as antes de construir em cima |
| `**Review:** sent at <hash>` e nenhum `review.md` | espere o revisor; envie de novo só quando ele não puder mais responder (sessão nova) e diga isso na linha |
| `review.md` e nenhuma linha `**Fix pass:** done` | a passada de correção |
| `**Fix pass:** done` | o relatório |
