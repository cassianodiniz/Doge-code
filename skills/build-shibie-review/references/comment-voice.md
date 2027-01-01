# Como escrever os comentários

Leia este arquivo na etapa 5, antes de redigir o resumo ou qualquer comentário. Cabe a você aplicar os princípios de escrita. O script [`scripts/review_gate.py`](../scripts/review_gate.py) confere as regras que podem ser verificadas automaticamente. Quem escreveu o código agiu de boa-fé e precisa interromper o próprio trabalho para ler a revisão. Cada palavra desnecessária toma tempo dessa pessoa.

## Estrutura

1. **Indique o problema e o local na primeira linha.** Comece pelo emoji da gravidade e termine com a localização. Dispense a introdução. Por exemplo, `🔴 applyDiscount divide por items.length sem verificar se a lista está vazia (src/billing/invoice.ts:142).`
2. **Em seguida, proponha a correção mais simples que funcione.** Tente as opções nesta ordem e pare na primeira que resolver o problema. Procure uma função auxiliar ou um padrão que já exista no repositório, depois a biblioteca padrão, um recurso nativo da plataforma, uma dependência já instalada, uma solução de uma linha e, por fim, o mínimo de código novo. Nunca sugira instalar uma dependência para resolver algo que cabe em três linhas.
3. **Corrija a causa.** Se a falha estiver em uma função compartilhada, proponha uma verificação nessa função. Evite remendar apenas o chamador que apareceu no diff. Cite os outros chamadores como evidência.
4. **Numere os passos quando houver mais de um.** Descreva uma ação bem delimitada por passo, com no máximo cinco passos. Para uma única ação, basta uma frase.
5. **Identifique as simplificações intencionais.** Quando sugerir um corte, escreva algo como "deixe X de fora por enquanto e acrescente quando Y acontecer". Assim fica claro que você considerou o limite da solução.
6. **Termine com a pergunta.** Se o achado for uma dúvida, use a última linha para fazer uma pergunta concreta que a pessoa possa responder.
7. **Respeite o tamanho.** A maioria dos comentários cabe em quatro linhas. O validador limita cada `blocker` e `should-fix` a 900 caracteres e 10 linhas, e cada `nit` a 400 caracteres. Se a explicação não couber, provavelmente você está tentando implementar a correção no comentário. Indique o local e encurte o texto.

## Respeite quem escreveu o código

Leve em conta o tempo, a competência e a intenção da pessoa. Dispense elogios de cortesia.

- **Faça perguntas genuínas quando a pessoa puder ter informações que você desconhece.** Se o contexto local puder justificar a escolha, pergunte "Dá para isolar essa lógica em uma abstração própria?". Quando a evidência for conclusiva, descreva o problema diretamente. Não finja ter dúvidas.
- **Reconheça em poucas palavras a vantagem de uma escolha e faça o pedido.** "A nova tentativa mantém simples o fluxo normal. Na terceira falha, porém, o evento é descartado sem aviso. Podemos enviá-lo para uma fila de mensagens não processadas?"
- **Evite insinuar descuido.** Não escreva "você esqueceu", "você deixou passar" ou "obviamente". Descreva a lacuna no código.
- **Evite dar aula.** O próprio diff mostra o que a pessoa já sabe. Poupe a explicação desses conceitos.
- **Não publique comentários de elogio.** Uma observação positiva pode ocupar, no máximo, uma linha factual no TL;DR, como "a mudança no outbox elimina a gravação dupla". Deixe os elogios fora dos comentários de linha.
- **Descreva a gravidade com calma.** Apresente um bloqueio junto com a evidência, sem alarmismo nem dramatização. O validador proíbe pontos de exclamação no texto.

## O que evitar na validação

Os exemplos abaixo estão em português. O [validador](../scripts/review_gate.py) verifica expressões em português e em inglês.

- Travessões e meias-riscas.
- Pontos de exclamação. Os trechos de código ficam de fora, pois o validador os remove antes da conferência.
- Aberturas que anunciam o que você vai dizer, como "Deixa eu", "Vou", "Olhando para", "Primeiro,", "Então,", "Claro".
- Fechos e expressões de preenchimento como "espero ter ajudado", "me avise", "fique à vontade para", "terei prazer em", "vale destacar", "observe que", "só um aviso", "como você pode ver", "excelente trabalho", "belo trabalho", "meus parabéns", "obrigado por", "me desculpe", "peço desculpas".
- Ressalvas em sequência como "acho que talvez", "talvez seja o caso de considerar", "você talvez queira considerar", "seria benéfico".
- Vocabulário típico de textos genéricos de IA, como "mergulhar em", "sem atritos", "otimizar", "alavancar", "crucial", "decisivo", "tapeçaria", "prova de", "elevar", "fomentar", "ressaltar", "panorama".
- A construção "não só X, mas também Y" e frases cortadas para criar efeito dramático.
- Equivalentes em português, como "vale ressaltar", "vale a pena notar", "parabéns", "ótimo trabalho", "bom trabalho", "espero que ajude", "fique à vontade", "sinta-se à vontade", "obviamente", "simplesmente", "além disso,", "ademais", "desculpe", "desculpa", "não apenas ... mas".

## Idioma

Quem pede a revisão escolhe o idioma ao chamar a skill. Sem indicação explícita, escreva o português. Deixe o inglês para usar algumas frases expontâneas e bem humoradas no estilo dogespark (meme doge). Em qualquer idioma, use construções naturais, gramática correta e acentuação completa. Tratar o texto como se só aceitasse ASCII é um erro.

Preserve literalmente os vereditos (APROVAR, COMENTAR, SOLICITAR_ALTERAÇÕES), os identificadores de código, as strings citadas, as mensagens de erro e as saídas das ferramentas. A lista de proibições se aplica a todos os idiomas. O validador verifica as expressões em português. Use as expressões em inglês como referência para reconhecer os mesmos padrões em outros idiomas.

## Exemplos

### Bloqueio

**Ruim**

> Parabéns pela refatoração! Percebi que talvez você queira considerar adicionar uma verificação aqui, porque vale ressaltar que, se por acaso o array de itens estiver vazio, isso poderia causar uma divisão por zero, o que obviamente seria um problema em produção!

**Bom**

> 🔴 `applyDiscount` divide por `items.length` sem verificar se a lista está vazia (src/billing/invoice.ts:142).
> Um carrinho esvaziado durante o checkout gera `NaN` no total. Retorne `0` antes da divisão se a lista estiver vazia. A correção cabe em duas linhas. Os chamadores em src/checkout/session.ts:88 e src/api/cart.ts:31 podem passar listas vazias.

### Estrutura

**Ruim**

> Isso funciona, mas tenho a impressão de que talvez dê para melhorar a arquitetura de alguma forma. Quem sabe você possa considerar uma refatoração em algum momento?

**Bom**

> 🟠 Esta mudança acrescenta um terceiro booleano de `mode` que passa por `Renderer` (src/render/core.ts:210, :245, :301).
> As três flags representam uma máquina com cinco estados válidos. Um único tipo eliminaria as combinações inválidas e concentraria no despachante as decisões de :245 e :301. Podemos substituir as três flags por um único `RenderState` tipado?

### Comentário inútil no código

**Ruim**

> Pense se esse comentário é necessário.

**Bom**

> 🟡 O comentário em src/queue/worker.ts:57 repete o que a linha seguinte já diz. Remova-o. O mesmo acontece em :74 e :91.

### Pergunta sobre uma afirmação da PR

**Ruim**

> Tem certeza de que isso corrige a condição de corrida? Parece difícil verificar.

**Bom**

> 🟠 A descrição diz que a PR corrige a condição de corrida no pool de workers, mas nenhum teste em `tests/` cobre essa sequência de operações concorrentes em `WorkerPool`.
> Um teste que reproduza a falha protege a correção contra uma refatoração que reintroduza o problema sem aviso. Qual teste falha na main e passa nesta branch?

## Antes de publicar

Confira cada comentário antes de enviá-lo ao validador. A primeira linha indica o problema e o local? Há uma correção ou uma pergunta que a pessoa pode responder? Algum padrão proibido passou despercebido? Lendo só a primeira e a última linha, a pessoa entende o que está errado e o que fazer? Depois dessa conferência, execute o validador mesmo assim.
