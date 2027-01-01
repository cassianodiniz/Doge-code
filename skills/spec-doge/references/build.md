# Construção

Entregue o que o usuário pediu, com a qualidade que você assinaria. O plano aprovado é o que precisa ser verdade; você o constrói fatia por fatia, e o resto do caminho é seu. Sem lista de tarefas, sem arquivo de provas, sem imagens guardadas como evidência.

## Use a fonte como referência

Quando o plano marca uma fonte como vinculante, a referência é a fonte, não a descrição que o plano faz dela. Onde um critério discorda da fonte, pergunte antes de construir aquela parte.

## O que é fixo e o que é seu

Fixo: os critérios e as linhas de `Landing` que o usuário aprovou (mudá-los é renegociar com o usuário) e construir uma fatia por vez, S1 primeiro.

Seu: como dividir uma fatia, a ordem das fatias seguintes, onde ficam os arquivos, os nomes, o formato dos erros e as funções auxiliares. As convenções do repositório respondem a maior parte disso.

No `plan.md`, `Landing`, `Surface` e a forma dos dados armazenados só recebem acréscimos: uma porta encontrada no meio da construção é decidida por você e acrescentada, com a forma literal e a alternativa rejeitada, no commit que a fecha. O caminho, o desenho dele e `Changes underneath` continuam verdadeiros: se você tomar outro caminho, mude o passo correspondente naquele commit.

Uma escolha sua que dura mais que esta funcionalidade é um `AD-NNN` em `.specs/STATE.md`, escrito no momento em que você a faz, e `Changes underneath` cita o id ([memory.md](memory.md)). É o caso de uma convenção, de um padrão de API ou de uma mudança em código que outras telas ou módulos compartilham (o CSS de layout do app, uma função auxiliar comum, o formato de uma rota). Depois de uma compactação, os arquivos são tudo o que você tem: uma decisão que só o chat guardava é tomada de novo, de outro jeito.

## Fatia por fatia

Construa as fatias do plano uma por vez. Uma fatia atravessa todas as camadas de que o resultado dela precisa: a rota, a regra na camada testada, os testes dessa regra e a tela. Ela está pronta quando os testes da fatia estão verdes, uma pessoa consegue fazer aquilo no app rodando (quando há tela) e o commit foi feito. Só então vem a próxima.

A S1 vem primeiro e continua fina: o caminho mais curto que um usuário consegue percorrer de ponta a ponta, a primeira versão mínima que funciona inteira (tracer bullet). Ela põe em uso real o contrato entre as camadas (o formato da API contra a tela que a lê) antes que algo seja empilhado sobre ele, enquanto um formato errado ainda é barato de mudar. Alargue a partir daí, uma fatia por passada.

Não construa uma camada para todas as fatias e, depois dela, a camada seguinte. Uma camada que ninguém usou parece certa até o fim, quando a integração falha tarde. E uma compactação no meio dela não deixa nada que funcione, nem nada no git que diga até onde se chegou. Quando uma fatia desenhada no plano se revelar uma camada ("a API", "a tela"), corte-a de novo por resultado antes de construí-la.

## Testes

Escreva cada teste a partir de um critério e do valor concreto dele, não a partir da implementação (regra 2). Cada regra que o `Shape` põe na camada testada tem um teste que falharia se a regra estivesse errada: os dois lados de um filtro, um empate em uma ordenação, uma correspondência no meio de uma string. Testes extras são bem-vindos.

Os testes de cada fatia devem ser executados e passar antes do commit dela. Antes do último commit, rode os comandos do próprio repositório para testes, para build ou checagem de tipos e para lint: os que os scripts, o CI ou o `AGENTS.md` dele indicam. Um comando que já estava vermelho antes de qualquer mudança não é seu para corrigir: avise o usuário e diga isso no relatório.

## Telas

Testes verdes não mostram que uma pessoa consegue fazer o que o plano prometeu, nem que a tela se parece com o que foi pedido. Abra o app rodando em uma janela de navegador no tamanho de cada captura, que é o tamanho em pixels dividido pela escala; uma janela mais larga organiza a página de outro jeito. Faça o que o plano promete, como o usuário faria: clique, digite, filtre, selecione, a cada fatia que entra.

Quando as fatias de que um estado capturado precisa estiverem prontas, ponha esse estado ao lado da captura e corrija o que difere, exceto o que `## Differences from the source` lista. As telas que compartilham o estado que você mudou precisam continuar funcionando. Os prints servem para você comparar; nenhum é guardado como prova. Se você não conseguir chegar ao app, entregue os passos ao usuário.

## Como escrever o código

Mudança cirúrgica: não melhore código nem formatação vizinhos, e remova apenas o que a sua mudança deixou órfão. Fora do escopo do plano, não toque: relate um bug, anote uma melhoria. Dentro dele, não falta nada: o que um controle precisa para funcionar de verdade faz parte do trabalho, mesmo quando nenhum critério o cita.

## Commit

Cada fatia termina no seu próprio commit antes de a próxima começar, e a mensagem cita a fatia e os critérios que ela fecha (`feat(billing): suspend on a failed charge (S2, criteria 3-5)`). Depois de uma compactação, o plano lido contra o `git log` é o que diz até onde a construção chegou; trabalho que só existe na árvore precisa ser relido para ser confiável.

Siga a convenção de commit do repositório; onde não houver, use [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/). Nada de Co-Authored-By, Made-with ou outro trailer de agente, a menos que o repositório peça. Faça commit de `.specs/` junto com o código só quando o repositório a rastreia. Quando as mensagens forem Conventional Commits, rode `check_commit.py --message "<msg>"` antes de cada commit: uma mensagem reprovada é reescrita, não vai para o commit.

A construção termina com tudo em commit e a árvore limpa (regra 4). Ferramentas de navegador e de teste gravam arquivos enquanto você trabalha, como snapshots, traces e relatórios; `check_commit.py` lista o que não está rastreado. Apague o que uma ferramenta deixou para trás ou ignore do jeito que o repositório faz; nunca faça commit disso para obter uma árvore limpa.

O que o usuário define enquanto você constrói vai para a linha `**Settled mid-build:**` do plano, no mesmo turno em que ele diz, nas palavras dele.

Depois, envie a revisão: [review.md](review.md).
