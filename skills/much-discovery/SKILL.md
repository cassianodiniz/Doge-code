---
name: much-discovery
description: 'Transforma uma ideia vaga em um documento de design (design doc) que define com clareza o problema de produto e a solução técnica. Use para explorar um projeto novo, planejar ou desenhar a solução de um projeto ou sistema de grande porte, ou quando alguém pedir um "design doc". NÃO use para funcionalidades ou projetos já bem definidos. Nesse caso, use very-software ou spec-driven.'
disable-model-invocation: true
license: CC-BY-4.0
metadata:
  author: Tech Leads Club - github.com/tech-leads-club
  version: 0.10.0
---

# much-discovery

Descubra em que ponto o projeto realmente está. Entenda o problema. Decida se vale a pena resolvê-lo. Só então decida como.

```
SITUAÇÃO ──────→ PROBLEMA ──────→ VEREDITO ───────→ DECISÃO TÉCNICA
(em que ponto    (ainda sem       (parar ou          (duas soluções, com
 o projeto está)  propor solução)  registrar)         custos neste repositório)
```

**A sequência mostra o que precisa estar definido antes de cada decisão.** Conduza uma entrevista flexível. Pergunte o que já dá para responder com base no que ficou definido e pare quando não restar nenhuma pergunta que possa ser respondida. A ordem surge naturalmente. Para saber _como_ resolver, é preciso decidir _se_ vale a pena resolver. Para decidir _se_ vale a pena, é preciso saber _onde estamos_. Seguir quatro etapas rígidas leva a perguntar quanto o problema custa hoje em um projeto que nem chegou ao mercado.

O erro que esta skill procura evitar é **chegar cedo demais a uma solução**. Ele pode ocorrer mesmo quando todos os fatos estão corretos. Você propõe uma solução na segunda troca de mensagens, ouve “pode ser” e trata isso como uma decisão com toda a autoridade de uma escolha bem examinada. As orientações a seguir existem para dificultar esse atalho.

A entrega é um documento de design a partir do qual qualquer pessoa, equipe ou ferramenta possa planejar o trabalho sem ter participado da conversa. Mostre as decisões difíceis de reverter, o fluxo do caminho crítico, os estados e quem provoca as transições, o schema previsto e os contratos com os quais os consumidores poderão contar. Use diagramas quando o essencial forem as relações ou a ordem. Uma tabela com trinta valores literais já entra no nível de detalhe de uma spec.

Organize o documento por fatia vertical. Quem procura uma parte do trabalho deve encontrar na mesma seção o que muda (diff), o fluxo, o schema, o contrato, as decisões e as perguntas em aberto. Mesmo com todas as decisões registradas, o documento falhou se o Resumo não deixar clara a aposta, se a fatia não mostrar como sua parte funciona ou se o índice de Fatias não indicar quais já estão claras.

**O documento serve primeiro para que a equipe chegue a um entendimento comum sobre o projeto.** Mesmo um texto completo pode ser difícil de ler. A equipe precisa conseguir lê-lo de uma vez e sair de acordo sobre o que será construído e por quê. Também precisa entender as principais regras, os fluxos, o que é difícil de reverter e o que continua em aberto.

O documento descreve, em alto nível, um projeto que será dividido em uma ou mais funcionalidades. Quem escrever a especificação (spec) de cada uma, seja uma pessoa ou um agente, partirá de uma fatia e ainda precisará ler o código, definir os detalhes e fazer perguntas. Se o leitor tiver de juntar as peças sozinho, decifrar o vocabulário da skill, procurar decisões pelo número ou separar cinco fatos em cada parágrafo, você o perdeu. O mesmo acontece se o documento antecipar todas as dúvidas de implementação, até a última coluna, código de status ou método afetado. A equipe não consegue discutir um texto tão longo de uma vez e, quando chegar a hora da spec, esses detalhes já podem estar desatualizados.

## Regras críticas

1. **Não proponha nenhuma tecnologia antes do veredito.** Isso inclui bibliotecas, fornecedores e padrões. Se a descrição do problema já defende uma tecnologia, você apresentou uma solução antes da hora. Leve em conta o que o projeto já usa, o que a equipe se comprometeu a adotar e o que já começou a implementar. Essas são restrições. Descobri-las tarde pode reabrir o que a equipe resolveu no mês passado.
2. **Se a decisão estiver em aberto, pare no veredito.** Apresente-o e espere. Se na etapa Situação você constatou que alguém já assumiu o compromisso, registre-o em uma linha. Pedir uma aprovação cuja resposta já se conhece acostuma as pessoas a aprovar sem pensar quando a decisão realmente importa.
3. **Nunca apresente como candidata uma opção que você não colocaria em produção.** Sempre considere duas soluções. Dedique uma seção à segunda apenas se ela ainda for viável. Caso contrário, escreva uma frase sobre o que teria de ser verdade para que ela vencesse. Quem planejar o trabalho precisará saber qual condição a eliminou.
4. **Antes de buscar um número, diga qual resultado mudaria a decisão.** Dados sem uma pergunta consomem contexto sem ajudar. E **a falta de um número não permite concluir nada sobre o problema**. Em geral, diz algo sobre a instrumentação. Pergunte. Nunca deduza a dimensão do problema pela ausência de dados.
5. **Uma decisão só está tomada quando tem um valor concreto.** Especifique uma estrutura, um limite, um status ou um campo. As etapas seguintes rejeitam informações vagas. Aqui ainda é barato esclarecê-las.
6. **Não resolva aqui uma questão de alto impacto e pouca clareza.** Encaminhe-a para uma RFC ou um spike. Forçar uma resposta produz o registro mais caro de todos, uma decisão que parece definitiva e continua em aberto.
7. **Escolha a solução para o contexto deste projeto.** Recomende a solução mais simples que resolva o problema na dimensão observada. Para justificar algo mais complexo, identifique uma condição que já existe ou está próxima de se concretizar, com evidências. Evite adotar uma arquitetura só porque ela é referência. Outras opções podem ajudar o leitor a entender o cenário. Identifique-as como contexto, uma linha por opção, sem apresentá-las como candidatas.

## A entrevista

Pergunte o que já dá para responder. Toda pergunta cujos pré-requisitos estejam resolvidos é válida. Se algum pré-requisito continuar em aberto, a resposta será um palpite que você depois tratará como constatação. **Encerre quando não restar nenhuma pergunta que já possa ser respondida.** Percorrer todas as seções abaixo não é o critério de conclusão. Se uma pergunta importante estiver em uma seção que você ainda não visitou, faça-a mesmo assim.

**A existência de um tópico não obriga você a escrever um parágrafo sobre ele.** Para uma etapa sem informações de entrada, basta uma linha. Omita por inteiro uma seção sem conteúdo. Nunca deixe um título seguido de “N/A”. Isso vale tanto para as perguntas quanto para o documento. Assim, a mesma skill atende a uma mudança de duas horas e a um trimestre de trabalho.

**Acompanhe cada pergunta de uma linha com a resposta que recomenda e o motivo.** Assim, o usuário pode concordar com uma palavra ou discordar com uma frase. Perguntar sem recomendar nada transfere para ele o trabalho que veio buscar aqui. Se você não tem uma recomendação, em geral vale investigar a questão primeiro.

**Investigue os fatos e pergunte ao usuário sobre as decisões.** Resolva por conta própria o que puder descobrir no repositório, no sistema de acompanhamento de issues ou na documentação. Gastar a atenção de alguém com fatos que você poderia consultar transforma a sessão em um formulário. A opinião sobre o produto, as prioridades e a tolerância ao risco cabem exclusivamente ao usuário.

Mesmo que haja muitas perguntas possíveis, faça uma por vez quando as respostas dependerem umas das outras e duas quando forem independentes. Os pré-requisitos determinam **o que já se pode perguntar e quando terminar**. A quantidade de perguntas prontas para ser feitas não determina quantas enviar de uma vez. Diante de dez perguntas juntas, as pessoas tendem a concordar com tudo.

**Algumas perguntas não se resolvem em uma conversa.** Para avaliar a experiência desejada ou escolher entre uma página e três, a pessoa precisa ver algo e reagir. Insistir pode dobrar a duração da sessão sem produzir uma decisão. Identifique isso na hora. Encaminhe para um spike quando só construir puder dar a resposta, ou para um designer quando for preciso ver a solução. Identificar esse próximo passo já é um resultado válido.

## Situação

Para descobrir quais perguntas valem a pena, situe o projeto nos pontos a seguir. Errar aqui dá ao usuário a impressão de que a entrevista trata de outro projeto.

**Em que ponto o projeto está.** Um produto em uso regular tem uma realidade atual que se pode medir. Um produto que ainda não foi lançado não tem histórico de uso. Tratar essa ausência como um custo pequeno e perguntar quatro vezes pelo custo atual só produz respostas vazias, que parecem enfraquecer a justificativa do projeto. Em um projeto em construção, o roadmap já escrito e o código em andamento podem dizer mais que as métricas.

**Se a decisão continua em aberto.** Às vezes ninguém decidiu, e esse é o motivo da sessão. Em outros casos, o roadmap, o planejamento do trimestre ou alguém em posição de liderança já assumiu o compromisso. Registre quem decidiu e concentre a sessão no desenho da solução. Pergunte antes de presumir que a decisão está em aberto. Os dois casos têm poucas perguntas em comum.

**Que trabalhos em andamento se relacionam com a proposta.** Consulte as fontes disponíveis que sejam fáceis de verificar, como branches ativas, o ciclo atual no sistema de issues, a base de conhecimento conectada e os documentos de design que esta skill já produziu. **Pergunte sobre o restante.** Quem participa da conversa sabe o que a equipe começou na semana passada e pode informar mais que essas consultas. Não dependa da existência de nenhuma dessas fontes. Projetos sem sistema de issues ou wiki são comuns. O repositório e a pessoa que responde sempre bastam.

**O que está em jogo.** Avalie quanto custaria errar, independentemente da duração do trabalho. Uma mudança que alguém desfaz em uma tarde e outra que migra os dados de todos os usuários podem ter o mesmo tamanho no roadmap. Aqui, a diferença entre elas determina quanto do restante da investigação vale a pena fazer.

O trabalho em andamento muda a resposta. Se outra equipe já implementou metade da funcionalidade, o trabalho passa a ser uma extensão dela. Trate como definida uma decisão fechada em um documento de design anterior. Reabri-la só gera retrabalho. Se alguém já está reescrevendo um arquivo, você ainda pode escolher outro ponto de integração e evitar o conflito sem custo.

Registre cada informação onde o leitor vai precisar dela. Seis semanas depois, deve ficar claro que a descrição do problema é breve porque o produto ainda não tinha sido lançado.

- Abra Contexto e problema com a situação atual do projeto.
- Indique no Status do cabeçalho quem assumiu o compromisso.
- Termine o Resumo com o que está em jogo.
- Sobre o trabalho em andamento, escreva uma frase sobre o precedente que será reaproveitado e outra sobre o que ficará de fora. Deixe de fora hashes de commit e nomes de métodos.

**Em alguns casos, o trabalho dispensa uma etapa de descoberta. Cabe a você apontar isso.** Se for possível desfazer a mudança em uma tarde, o alcance de um erro for pequeno e ninguém discordar, apresente a recomendação em um parágrafo e pare. Não produza documento, veredito nem seções. Se a descoberta nunca puder recusar uma funcionalidade, vira mera formalidade. Se nunca puder dispensar a própria sessão, as pessoas aprendem a evitá-la até quando precisam dela. As três condições têm de valer ao mesmo tempo. Se faltar qualquer uma, conduza a sessão.

## Problema

Nesta fase, deixe a discussão técnica de lado. As pessoas costumam chegar com uma solução em mente, como “precisamos de um cache” ou “deveríamos trocar de fornecedor”. Primeiro, descubra a que problema essa solução tenta responder. Em geral, foi a primeira ideia que surgiu e ainda não houve comparação com outras.

**Comece identificando o tipo de problema.** Cada tipo exige perguntas diferentes. Usar as perguntas erradas pode levar você a uma conclusão equivocada com grande convicção.

- **Dor.** Algo acontece hoje e tem um custo que você pode medir.
- **Ausência.** Falta uma funcionalidade em um produto que já existe. Como ninguém realiza essa operação no produto, não há uma experiência de uso que cause dor diretamente.
- **Construção.** É a próxima parte de algo ainda em desenvolvimento. O produto ainda não chegou aos usuários. Não há uso atual, alternativa em uso nem usuário a quem perguntar.

A maioria das funcionalidades novas se enquadra no segundo tipo. Se você fizer as perguntas de dor, todas parecerão simples preferências. Se aplicar ao terceiro tipo as perguntas de qualquer um dos outros dois, as respostas vazias darão a impressão de que falta justificativa para um trabalho cuja necessidade nunca esteve em discussão.

Para **dor**, descubra **quem sofre o problema** com precisão suficiente para conversar com essa pessoa. Pergunte **quanto custa hoje** na unidade que a empresa de fato sente, como minutos, chamados, churn, reembolsos ou alertas de plantão. Investigue **o que acontece se nada mudar**. Se ignorar a situação não custa nada, trata-se de uma preferência.

Para **ausência**, pergunte **quem não consegue fazer isso hoje**. Em seguida, faça a pergunta central desta fase. **O que essas pessoas fazem no lugar?** Ninguém fica parado esperando pelo software. As pessoas usam uma planilha, seguem um processo manual, abrem um chamado, recorrem a um concorrente ou desistem sem avisar. **A alternativa que usam hoje é a evidência.** Ela é observável, já existe antes da funcionalidade e cumpre o mesmo papel que o custo atual nos casos de dor. Depois, investigue **o que continuará impossível** se isso nunca for construído e **quem continua indo embora** por esse motivo.

Para **construção**, parta do compromisso assumido. **O que essa parte deveria viabilizar**, segundo o roadmap, a apresentação da proposta ou um documento de design anterior? **O que fica parado sem ela** no próprio projeto? Identifique o que não pode começar, o que precisará de um stub e o que terá de ser escrito duas vezes. Por fim, pergunte **por que fazer agora em vez de esperar pela próxima parte**. Durante a construção, quase tudo valerá a pena em algum momento. A ordem é a única decisão que continua em aberto nesse caso.

Nunca aplique as perguntas de um tipo a outro. Em um caso de ausência, a pergunta “o que quebra se não fizermos nada?” tem resposta óbvia. Nada quebra porque a funcionalidade ainda não existe. Em um caso de construção, a resposta verdadeira, “o projeto para”, pode soar como uma tentativa de justificar o trabalho a qualquer custo. Usar essas respostas como evidência contra a proposta pode levar a equipe a desistir de tudo que poderia criar.

Seja incisivo. Quando receber uma resposta vaga, aprofunde-a no mesmo turno. Se ouvir “os usuários estão frustrados”, pergunte quais usuários, fazendo o quê e com que frequência. Questione toda abstração até chegar a um número ou a um nome. Evite acumular respostas vagas para tentar conciliá-las depois.

**Quando não houver usuário final**, como em uma refatoração ou em trabalho de infraestrutura ou plataforma, só mudam os envolvidos. O problema afeta quem está de plantão, a próxima funcionalidade ou a equipe. A jornada passa a ser a sequência operacional que alguém segue hoje para fazer deploy, depurar ou recuperar o sistema. Pular as perguntas porque o trabalho é interno faz com que ele perca sempre a disputa com funcionalidades novas.

### Evidência

Antes de buscar qualquer dado, diga qual número mudaria a decisão. Depois, busque esse número. Resista à tentação de coletar tudo. Consultar um dashboard sem uma pergunta específica consome contexto e alonga o documento sem melhorar a decisão.

Veja quais fontes o projeto oferece. Use o que estiver disponível, como métricas de uso, monitoramento de erros, logs, sistema de issues e volume de chamados. Nunca torne a investigação dependente de uma dessas fontes. No mínimo, você sempre tem o próprio repositório.

**A ausência de um número, por si só, não comprova nada.** “Medimos e o valor é baixo” diz algo sobre o problema. “Ninguém instrumentou isso” diz algo sobre a instrumentação. A falta de registro não reduz a frequência real de um evento. Confundir as duas situações faz um problema sem medição parecer pequeno.

Se faltar o número, **pergunte e nunca deduza**. As pessoas podem ter informações do suporte, das vendas ou da própria semana de trabalho. Isso vale mais que presumir silenciosamente que o custo é alto ou baixo. Registre o que ninguém consegue medir e o que os participantes relataram no lugar, identificando cada informação pelo que é. Às vezes o melhor primeiro passo é viabilizar a medição. Nunca decida isso automaticamente. Se a funcionalidade nem existe, ainda não há o que instrumentar nela.

**Colete as evidências durante a entrevista.** Elas servem para chegar ao veredito. Depois, inclua em Contexto e problema, na linha em que o leitor precisa dele, o número que influenciou a decisão. Uma lista separada com todas as medições e lacunas expõe o processo de análise. O documento registra as decisões.

Abra uma subseção Evidência em Contexto e problema só quando o leitor precisar de mais de um número para confiar no diagnóstico ou precisar entender o comportamento atual do código para acompanhar o design. Apresente os dados de uso em uma tabela com a interpretação de cada número. Descreva o comportamento atual em uma lista com rótulos. Se medir o problema exigir um evento que ainda não existe, crie uma fatia para ele.

### Jornada

Percorra a sequência que a pessoa realmente segue e confirme com ela o que entendeu. Nesta etapa, dispense o diagrama, o mapa e a persona. Levante **os estados que importam e o que deve acontecer em cada um**. Quem planejar o trabalho precisará dessas respostas e, se faltarem, acabará inventando-as.

Investigue a jornada depois das evidências. Um número pode mudar quais estados merecem atenção. Se quase todo o volume segue um caminho, faça perguntas específicas sobre os estados vazio, expirado e abandonado desse caminho. Para os mesmos estados do outro caminho, talvez baste uma linha. Explorar todas as ramificações com a mesma profundidade produz um mapa que ninguém lê.

Toda sequência real tem mais estados do que o fluxo ideal que as pessoas costumam descrever. Procure o estado vazio, o primeiro uso, a nova tentativa, a operação pela metade, a expiração, a falta de permissão e o caso em que a pessoa sai e volta no dia seguinte. Formule perguntas concretas sobre esses estados e registre as decisões do usuário.

Aqui interessam os **casos de borda do produto** e o que deveria acontecer em cada um. Deixe para depois as questões de engenharia que afetam várias partes do sistema, como concorrência, idempotência, autorização e observabilidade. Examine-as à luz do código. Só as decisões difíceis de reverter entram em Decisões-chave. As demais ficam para o plano. Quando a resposta depender de uma opinião sobre o produto, pergunte agora. Quando depender do repositório, espere.

**A jornada não tem uma seção própria no documento.** Investigue-a como questão de produto antes do veredito. Depois, registre cada estado confirmado na tabela de comportamento da fatia responsável, ao lado do que vê quem faz a chamada. Repetir a jornada inteira no início e os contratos dentro de cada fatia obriga quem planeja a conciliar duas descrições dos mesmos fatos.

Quando o trabalho envolver uma sequência visível ao usuário, oriente o leitor com um diagrama de fluxo em Como funciona e uma linha por passo. Assim, ele verá o percurso antes de entrar nos estados. Se nenhuma fatia alterar determinado estado, indique em uma linha sob o índice de Fatias qual código existente já cuida dele.

### Delimite esta rodada

Diga quais perguntas a investigação responderá e quais ficarão de fora. Obtenha acordo sobre esse limite antes de explorar as opções. A pesquisa não tem um fim natural. A fase seguinte exige ler o código para cada opção, e essa é a parte demorada. Sem um limite combinado, “entender o problema” pode virar uma auditoria completa do repositório.

### Alternativas mais baratas do que construir

Amplie o conjunto de soluções uma única vez, aqui, antes do veredito. Você acabou de separar o problema da solução que alguém trouxe. É fácil levar a mesma solução para a fase técnica e acabar com duas maneiras de implementar a ideia errada. Essa é uma das falhas mais difíceis de perceber porque cada passo parece um avanço.

Pergunte o que eliminaria o custo que você acabou de medir sem construir o que foi proposto. Considere mudar um valor padrão, eliminar uma etapa em vez de dar suporte a ela, ou ajustar um texto que gera confusão logo no início. Fazer os dez primeiros casos à mão costuma revelar o que vale construir. Outra opção é resolver apenas a parte responsável pela maior parcela do custo. Considere também comprar uma solução pronta.

**A compra é a única alternativa que exige uma consulta externa nesta etapa.** Limite a consulta a descobrir se existe um produto para isso e quanto ele custa, em ordem de grandeza, em comparação com as semanas de trabalho que pouparia. Não faça um levantamento de fornecedores. Identificar uma categoria de produto é compatível com a regra 1. Deixe a análise de como outras equipes resolveram o problema para a seção Soluções anteriores.

Em geral, dá para descartar cada opção em uma linha. Mostre ao usuário que você as considerou. Assim, seguir o caminho mais caro será uma escolha consciente. Quando uma alternativa se sustenta, esse pode ser o momento de maior retorno da investigação. Faça isso agora. Depois do veredito, a discussão se concentra no desenho e no custo da solução. Dificilmente alguém voltará a discutir _o que_ construir enquanto compara _como_ construir.

## Veredito

**Se o compromisso já foi assumido**, registre em uma linha quem decidiu e quando. Siga diretamente para o desenho da solução. Há uma exceção específica. Se a investigação do problema contradisser o compromisso, exponha a contradição com clareza e pare. Essa descoberta justifica interromper um plano já definido. Fora desse caso, não peça de novo uma decisão que já foi tomada.

Se a decisão estiver em aberto, considere de fato os quatro resultados possíveis. Você pode recomendar **construir**, **construir algo menor ou diferente**, **adiar** ou **não construir**. A recomendação de construir só tem valor quando você também pode recomendar as outras três opções.

Em um projeto em **construção**, o veredito trata principalmente da sequência. Raramente faz sentido desistir de uma parte em torno da qual o projeto foi concebido. Já “deixar para depois de X” costuma ser uma opção real. Avalie o que fica parado nesse intervalo e o que precisará ser escrito duas vezes se essa parte vier depois.

Cuidado com a segunda opção. “Algo menor ou diferente” é uma nova proposta. Confira se a análise do problema ainda a sustenta. Diga que parcela do custo medido ela elimina e que parcela mantém. Sem isso, uma solução para um problema ligeiramente diferente pode ser aprovada só porque custa menos.

**Adiar ou desistir também exige justificativa.** É comum exigir evidências para construir e aceitar a inação por padrão quando ninguém mediu o problema. Isso favorece a inação. Para “adiar” e “não construir”, estime o custo de manter a situação atual e diga o que precisaria mudar para rever a decisão. Use **as mesmas unidades** em que estimou o custo de agir. Quando um lado apresenta semanas de engenharia e o outro só adjetivos, os adjetivos sempre perdem. Em geral, esse é o lado do cliente.

Apresente o veredito e o motivo nos termos definidos na análise do problema. Compare o custo de não fazer nada com o de agir. Em seguida, **pare**. Espere a confirmação do usuário antes de discutir qualquer opção técnica. Só ele pode autorizar o avanço nesse ponto.

**Na conversa, o veredito é um ponto de parada. No documento, ocupa uma linha.** Registre-o somente no Status do cabeçalho. Em português, use `confirmado por <quem>, <data>` ou `recusado` com o motivo. Em inglês, use `confirmed by <who>, <date>` ou `declined` com o motivo. A justificativa, os caminhos mais baratos e a comparação dos quatro resultados ficam na conversa. Quem precisar desses detalhes pode consultar a pessoa que confirmou. Não crie uma seção Veredito para repetir o cabeçalho.

### Como definir se funcionou

Todo veredito envolve uma aposta. Se ninguém conferir o resultado, ela continuará sendo uma opinião datada. Antes de qualquer discussão técnica, diga o que faria o trabalho valer a pena. Use **a unidade do próprio problema**, identificada em Evidência. Se o custo era o número de reembolsos, meça o sucesso em reembolsos. Se era o tempo de trabalho manual, use minutos. Trocar de unidade pode tornar impossível reconhecer que a aposta deu errado.

**Colocar a funcionalidade em produção, por si só, não comprova sucesso.** A entrega já foi combinada e pode acontecer mesmo que o problema de todos continue igual. Confundir entrega com sucesso é um erro comum justamente porque a entrega é garantida pelo compromisso. O mesmo cuidado vale para qualquer número que só aumenta.

Reserve uma linha para cada um destes três pontos.

- **Funcionou se** — o resultado esperado e o prazo aproximado.
- **Sinal inicial** — algo que dê para observar em dias, sem ter de esperar trimestres. Inclua o sinal de que a aposta está dando errado para que ainda dê tempo de agir a baixo custo.
- **Revisão** — uma data ou um gatilho e quem conferirá o resultado. Sem isso, ninguém o verifica. É ao rever a decisão que se aprende com ela.

Quando houver pouco em jogo, basta a primeira linha. Marcar uma revisão para uma mudança que ninguém voltaria a examinar acostuma a equipe a pular essa parte até em mudanças que exigem acompanhamento.

**Todo documento com veredito de construir inclui a seção Como saberemos que funcionou. Cada meta aparece ao lado da forma de medi-la.** Se ainda não der para medir uma meta, escreva “ainda não é possível medir” na célula e registre a pendência na tabela Em aberto. Alguém terá de definir a medição ou a instrumentação passará a ser uma fatia.

Se ninguém conseguir definir o que seria sucesso, não invente uma resposta nem remova o título. Declare na seção que o sucesso ainda não foi definido e inclua na tabela Em aberto uma linha com quem precisa decidir. A ausência da seção sugere esquecimento. Uma lacuna explícita pode ser resolvida.

Se o resultado não puder ser medido, mantenha a distinção de Evidência entre ausência de registro e valor baixo. Siga um de dois caminhos. Indique um sinal observável que dispense uma métrica, como a planilha deixar de ser atualizada, o chamado de suporte parar de se repetir ou a etapa manual sair do runbook. Ou identifique o que seria preciso instrumentar e se isso faz parte deste trabalho. Em um projeto em **construção**, o sinal é estrutural e verificável. A parte que estava esperando pode começar e o que dependia de um stub passa a usar a implementação real.

**Se a medição exigir um evento que ainda não existe, implementar esse evento faz parte do trabalho e entra no plano.** Esse é o único ponto da seção que vira tarefa de planejamento. Nada mais aqui vira critério de aceitação. Um teste no momento do merge não pode comprovar que “os reembolsos caíram um terço”. Levar essa meta para os critérios pode bloquear uma implementação correta ou levar alguém a enfraquecer o critério até o teste passar.

Se o veredito for **adiar** ou **não construir**, inclua apenas o cabeçalho com o status de recusa (`recusado` ou `declined`) e o motivo, seguido de Resumo, Contexto e problema e Escopo. Registre em Escopo o que teria de mudar para reabrir a decisão. Não invente um design nem fatias para o trabalho recusado.

## Decisão técnica

Agora examine o repositório. Faça isso **antes** de propor qualquer opção e antes de consultar fontes externas. Para avaliar uma solução, considere também quanto custa implementá-la _neste projeto_. A mesma escolha pode ser óbvia em uma base de código e absurda em outra. Quem propõe primeiro e confere depois tende a defender a posição que já tomou. Quem lê um benchmark antes de examinar o projeto tende a interpretar o próprio código pelas condições de outra equipe.

### O que o repositório revela

**A frequência de alterações no código (churn) não diz qual opção é a certa. Diz quanto custa errar.** Use-a para calibrar quanta robustez a solução exige. O histórico do Git torna esse sinal especialmente acessível. Uma decisão difícil de reverter em um arquivo alterado duas vezes por ano pode custar pouco se estiver errada. Em um arquivo alterado toda semana, o custo pode se repetir semanalmente. Quando já for evidente que o custo é muito baixo, confira com um comando e siga em frente. Um projeto de três meses ainda não tem histórico suficiente para essa análise.

Nunca interprete o churn isoladamente. Poucas alterações podem indicar estabilidade, abandono ou uma parte tão difícil de alterar que todos a evitam. Muitas alterações podem indicar uma área central do negócio ou código mal dividido. Dois sinais fáceis de consultar ajudam a distinguir os casos.

- **Quantas pessoas diferentes alteram o código.** Com muitos autores, mudar algo exige coordenação além da edição em si.
- **Quando foram as últimas alterações.** Se a área continua mudando depois de seis meses, sua estrutura ainda não se estabilizou. É cedo para criar uma abstração.

**Dê precedência às convenções do repositório.** Se o projeto já resolveu a questão em análise, mantenha a solução existente, a menos que você consiga apontar um problema concreto nela. Dizer que a alternativa é mais elegante não basta. Em caso de empate, prevalece a solução estabelecida. Se a ideia externa ganhar só porque é mais interessante de descrever, uma sequência de melhorias aparentemente razoáveis pode fazer o produto perder a consistência.

### Soluções anteriores

Alguém já resolveu uma versão deste problema. Ler como fez isso custa pouco em comparação com aprender em produção. Aplique a mesma disciplina usada para os números. **Antes de consultar um benchmark, diga o que ele poderia mudar na decisão.** Uma pergunta ampla como “o que os outros fazem?” pode render três parágrafos sobre uma empresa com uma realidade muito diferente da sua.

Vale trazer de volta três tipos de informação.

- **A estrutura que se repete** em equipes independentes. Quando todas separam as responsabilidades no mesmo ponto, isso costuma indicar uma necessidade real.
- **A falha que todos relatam.** É a descoberta mais barata desta investigação. Você pode evitar um caso de borda lendo o relato de outra equipe antes de colocar o código em produção.
- **O que se revelou desnecessário.** Procure relatos de equipes que explicam o que removeram.

**Nunca transfira automaticamente as premissas de escala.** Uma empresa com mil vezes o seu tráfego publicou um design para as restrições dela. Adotá-lo pode fazer você pagar por um problema que não tem. Se o benchmark justificar uma solução mais complexa, indique quais condições vocês compartilham. Se nenhuma se aplicar, registre que o exemplo é interessante, mas irrelevante para a decisão. Aproveite a restrição que explica o design, nunca o design em si.

A ausência de exemplos comparáveis também é um resultado. Talvez o problema seja incomum ou a formulação esteja errada e ninguém use esse nome. Neste segundo caso, vale voltar e rever a formulação.

**Pule toda esta etapa quando as consequências de errar forem pequenas.** Se todos os participantes já conseguem visualizar a solução, dispense a pesquisa bibliográfica. Também não conte com acesso à web em todo ambiente. Quando ele faltar, diga isso. Evite deduzir de memória o que um produto faz hoje. A seção “Ordem de consulta das fontes” proíbe inventar esse tipo de restrição.

Cite em Referências o que você de fato leu e usou como base para a pesquisa. Inclua apenas os documentos pertinentes, como o roadmap, registros de decisões, documentos de design anteriores e referências externas. Cite os caminhos de código junto ao fato que eles comprovam, sem repeti-los em Referências.

### Duas soluções

Compare o desenho da solução como um todo. Apresentar duas opções para cada uma de oito decisões deixa o leitor diante de dezesseis opções. A escolha relevante costuma estar na estrutura geral. As decisões menores decorrem dela e cabem em uma linha cada.

**A primeira solução é a mais evidente.** É a que o contexto já sugere, com a melhor relação entre valor e esforço, que uma equipe sensata colocaria em produção. **A segunda resiste melhor ao longo do tempo** e custa mais agora. Compare sempre o custo de investir agora com o de pagar depois. Explicitar essa diferença obriga a segunda solução a representar uma aposta distinta, em vez de uma variação de estilo.

Diga em que condição cada solução vence. Assim, quem discordar poderá apontar um erro na premissa. Por exemplo, “essa condição não vale aqui, alteramos essa área todo mês” ajuda mais do que “prefiro a outra”.

**Comece recomendando a solução mais simples. A mais robusta precisa demonstrar por que merece a preferência.** É normal que ela vença. O ponto de partida protege a equipe de pagar hoje por uma previsão de escala que talvez nunca se concretize. Expresse a condição no presente e verifique-a. Troque “talvez precisemos de uma segunda região” por uma constatação verificável, como “operamos em uma região e o roadmap não prevê outra”.

**Quando a condição se confirmar, diga isso e mude a recomendação.** Você já procurou essas evidências em Situação. Um compromisso no roadmap, uma parte em andamento que depende da solução ou um segundo consumidor que já existe podem justificar o investimento. Só trate uma necessidade como próxima se houver um fato desse tipo. Nesses casos, entregar a solução mais simples agora pode significar construir tudo duas vezes.

**Examine também o custo de uma solução insuficiente.** Construir além do necessário desperdiça dinheiro de forma visível. Construir de menos pode exigir uma reescrita e ainda gerar falhas até lá. Esses custos costumam ficar fora da estimativa. Ao recomendar a solução mais simples, diga **em que situação ela deixará de atender** e o que obrigaria a reescrevê-la. Se você não consegue apontar nenhum dos dois, só descreveu uma solução e a escolheu por padrão.

**Identifique as opções além das duas principais como contexto** (regra 7). Se houver três abordagens conhecidas e duas já estiverem descartadas, cite as três e explique em uma linha cada exclusão. O leitor verá quais possibilidades existiam e como a escolha se restringiu. Não inclua essas opções extras em Decisões-chave nem desenvolva alternativas fracas só para fazer a recomendação parecer inevitável. É isso que a regra 3 evita.

Se a segunda solução já estiver descartada, não lhe dedique uma seção. Basta uma frase como “a versão mais robusta só compensa se esperarmos N, e essa não é a nossa previsão”. Quem planejar o trabalho saberá qual alternativa foi rejeitada e qual condição a eliminou.

### O que entra no documento

Registre **as decisões fundamentais de produto, contratos, modelo de dados e direção técnica, com as principais regras e fluxos**. Deixe para a spec de cada funcionalidade tudo o que ela puder deduzir dessas decisões. Aplique as cinco regras a seguir enquanto escreve.

1. **Registre cada fato em um único lugar.** Tudo o que for difícil de reverter (o que a very-software chama de “porta de mão única”) fica em Decisões-chave. A fatia cita o código e o nome da decisão, como “D2 (um Payment por Invoice)”, e segue adiante. Identifique o registro ou a restrição que sustenta a regra uma única vez, em Dados da fatia que o cria.

   Se uma consequência exigir trabalho, identifique a fatia responsável. Essa fatia mostra a obrigação em Comportamento. Quem escreve a spec parte da fatia e pode deixar passar algo que só aparece na decisão. Uma consequência sem responsável pode acabar sem implementação ou ser implementada duas vezes.

   Apenas três índices podem apontar para um fato registrado em outro lugar. São eles o Resumo, a tabela de Decisões-chave e a tabela Em aberto. Cada índice nomeia o fato e inclui um link para onde ele está explicado. Se o índice também o explicar, já haverá duas versões. Repetir dez decisões oitenta vezes torna o texto cansativo mesmo quando cada seção parece justificada isoladamente.

2. **Inclua um fato se a resposta a pelo menos uma destas perguntas for sim.** Duas pessoas da equipe poderiam discordar dele ou se surpreender com ele? Se isso mudasse depois do lançamento, seria preciso avisar alguém de fora da equipe ou migrar dados? Se as duas respostas forem negativas, deixe o fato para a spec. É o caso de algo que qualquer pessoa competente deduziria ao implementar e que um único pull request poderia alterar depois.

3. **Limite os identificadores a rotas, tabelas, colunas, classes e termos do glossário.** Deixe de fora os nomes que caberá à spec definir, como um método novo, um token de container, um caminho de arquivo ou um seletor CSS. Só cite código existente quando o design tiver algo a dizer sobre ele. Pode ser um precedente que não se deve copiar, uma rota que continuará igual e deixará uma lacuna ou uma interface pública que outro módulo chama. Descreva o que existirá. Listar arquivos a criar ou métodos a alterar já é planejar tarefas.

4. **Toda referência deve fazer sentido na própria página.** O documento pertence à equipe. Evite escrever na primeira pessoa do singular, porque o leitor não saberá a quem “eu” se refere. Na primeira menção a cada pessoa, indique seu papel. Explique cada identificador externo no ponto em que aparecer ou omita-o. Isso vale para tickets, perguntas numeradas de um documento de requisitos, códigos de tela e nomes de personas. Explicar que “Q-nn” indica uma pergunta numerada ainda deixa o leitor sem saber o que diz Q-03. Use cada código para uma só coisa. Se o material de origem usar o mesmo prefixo para prioridades e telas, renomeie uma das séries no documento. A cada referência que exige sair da página, uma pessoa pode desistir da leitura e um agente pode tentar adivinhar.

5. **Escreva um fato por frase e mostre a visão geral antes das decisões.** Se o parágrafo acumular quatro fatos separados por travessões e parênteses, transforme-o em lista ou tabela. Se responder a uma pergunta, comece com um trecho em negrito que identifique a pergunta. A ordem é fixa. Apresente o que será feito e por quê, como saberemos que funcionou, o que entra e sai do escopo, como funciona, as decisões, as pendências e as fatias. Para entender uma decisão sobre a ordem de duas gravações, o leitor precisa saber primeiro que dois processos gravam os dados.

**Meça o tamanho do documento.** A parte que a equipe lê em conjunto, do Resumo até Em aberto, deve ter cerca de 2.000 palavras. Para o documento inteiro, calcule cerca de 4.000 palavras e acrescente cerca de 250 por fatia além da oitava. Blocos de código ficam fora da contagem. É fácil achar que qualquer rascunho “dá para ler de uma vez”. Se passar do limite, corte repetições e detalhes que pertencem à spec. Nunca corte uma regra, um fluxo ou uma decisão.

**Aplique a regra 2 desta seção com atenção especial ao modelo de dados e aos contratos.** É nesses dois pontos que o design mais facilmente vira uma spec.

- **Modelo de dados.** Inclua os registros, a função de cada um, suas relações e cardinalidades, o que é novo e o que muda. Mostre a restrição que implementa uma regra de negócio, como a restrição de unicidade que garante um Payment por Invoice. Explique o campo cujo significado é uma decisão, como uma referência que aceita `null` para indicar “ainda não confirmado”. Se dois tipos de linha compartilharem uma tabela, diga como distingui-los. Deixe de fora os campos comuns a qualquer tabela e a descrição de tipo, nulabilidade e índice de cada coluna.
- **Contratos.** Inclua a interface exposta, com método, rota, o essencial da requisição e da resposta e quem a consome. Mostre as respostas que o cliente precisa tratar por representarem uma decisão de produto, como um conflito que devolve o registro existente ou um erro que indica ser seguro tentar de novo. Deixe de fora a validação de entrada e os erros comuns a qualquer API. Tudo o que cruza a fronteira entre equipes é contrato, inclusive fora do HTTP. Considere os eventos do fornecedor que um endpoint assina, um registro que outra equipe lerá depois e a interface pública chamada por outro módulo.

Se o repositório revelar algo que muda uma decisão ou um lançamento, como uma rota antiga que contorna a nova regra, a equipe precisa saber. Inclua uma linha na tabela Em aberto. O que só afeta a escrita do código fica para a spec.

### Parte inicial do documento

**O Resumo apresenta a solução** em três ou quatro ideias numeradas, mais uma linha sobre o erro que custaria caro. **Como funciona mostra a solução.** Inclua um diagrama geral e os poucos termos criados pelo documento. Mostre o ciclo de vida do registro e o diagrama de entidades sempre que mais de uma fatia depender deles. Apresente também a outra solução, a condição em que ela venceria e o que a solução escolhida não suportaria. Quem começa pelo início dificilmente encontrará um diagrama geral escondido na primeira fatia que alguém escreveu. Em ambas as seções, só mencione as camadas da arquitetura se o design se afastar das convenções do repositório.

**Decisões-chave** vem antes das fatias, com cinco a oito decisões. Mais de oito indica que a estrutura geral ainda não ficou clara. Dê a cada decisão um código e um nome curto, uma linha na tabela de índice e uma subseção própria. Use apenas os rótulos para os quais houver conteúdo. A maioria das decisões ocupa duas linhas, Regra e Consequência. Acrescente Cuidado e Alternativa quando couber.

Cada decisão define uma condição que deve sempre valer ou o lugar de uma responsabilidade. Deixe em aberto o mecanismo de implementação. “Um Payment por Invoice, sem Payment órfão se outra operação concorrente vencer” é uma decisão. Uma atualização condicional é apenas uma das formas de garantir isso. Especificá-la agora elimina as demais. Avise quando o precedente óbvio no código violar a regra. Uma frase como “Refund grava o status e o lançamento no livro-razão separadamente. Não repita esse padrão aqui” transmite uma restrição que quem escreve a spec não conseguiria deduzir e provavelmente ignoraria.

**Em aberto reúne só o que exige a ação de alguém.** Antes das fatias, inclua uma única tabela. Use uma linha por decisão ou ação necessária antes do lançamento. Registre cada RFC, spike, entrega pendente de design, resposta pendente de quem não estava na conversa, meta ainda sem medição e fato não verificado. Indique em cada linha o responsável, tudo o que a pendência bloqueia, a fatia que traz os detalhes e se o bloqueio afeta a spec ou só o lançamento.

Uma pendência que determina como construir a fatia bloqueia a spec. Uma pendência que só determina se a fatia pode entrar em produção bloqueia o go-live. É o caso de um parecer jurídico, de uma atualização do aplicativo cliente ou de um limite que as partes ainda precisam combinar. A fatia continua `clara` (`clear`), e o cabeçalho da própria fatia indica o que o go-live aguarda. Tratar os dois casos como bloqueios da spec paralisa trabalho que já pode começar.

Os defaults assumidos ficam na própria fatia, e o status informa quantos são. Eles só exigem ação se alguém discordar. Misturá-los às pendências pode transformar cinco itens que exigem acompanhamento em dezessete.

### Fatias

Organize o design por **fatia vertical**. Cada fatia reúne uma parte do trabalho que pode ser atribuída a uma equipe de ponta a ponta, do registro à operação que o modifica e à tela. Quem quiser entender uma operação só precisa ler uma seção. Agrupar todos os fluxos em Fluxos e todas as tabelas em Schema facilita a vida de quem escreve e dificulta a de quem lê.

**Primeiro delimite as fatias. Depois preencha cada uma.** O normal é ter de cinco a oito fatias, com um limite aproximado de dez. Acima disso, em geral há dois designs que compartilham uma decisão. Nesse caso, dedique o primeiro documento à decisão compartilhada. Se houver uma única fatia, use uma seção e dispense o índice.

“Pay Invoice” é uma fatia. “Escrever o serviço” é uma tarefa. Para nomear uma fatia, use um termo do domínio ou um identificador do código. Nunca improvise um nome com um verbo de ação. No texto, chame cada registro sempre pelo nome do glossário. Inclua no índice uma tabela com a fatia, o que passará a existir quando ela estiver pronta e o status. A coluna de status deve permitir identificar de uma vez o que está claro e o que depende de algo. Use `clara` (`clear`), `clara` com defaults assumidos, `bloqueada por` (`blocked by`) uma fatia ou pendência, `rfc`, `spike` ou `design`, conforme o idioma do documento.

**Pergunte a ordem das fatias. Nunca a deduza. Confira se ela respeita as dependências.** Cada fatia indica do que depende. Tudo o que ela usa, seja tabela, rota ou evento, precisa ser criado nela ou em uma fatia anterior. Uma fatia que grava em uma tabela criada mais adiante tem um problema de ordem que pode passar despercebido até a elaboração da spec. Mova a tabela para a fatia que primeiro grava nela ou altere a ordem das fatias.

Se uma decisão pendente bloquear a spec de uma fatia, o status deve indicar `bloqueada por` (`blocked by`) e o motivo. Nunca a marque como `clara` (`clear`) nem dê a entender no cabeçalho que ela já está pronta para planejamento. Quando várias fatias usarem o mesmo mapeamento ou tabela, descreva-o em Como funciona. Se a descrição ficar na fatia que melhor a explica, a primeira fatia que precisar dela pode ter de procurá-la em uma seção posterior.

Se o produto passar por um período de inconsistência entre a entrega de duas fatias, descreva-o em uma linha abaixo da ordem e diga se é permitido lançar o produto nesse estado. Isso pode acontecer quando uma rota antiga continua tratando um novo registro como antes.

**Cada fatia deve bastar para compreender suas decisões. Os detalhes de implementação ficam para a spec.** Abra a fatia com o que entrega, o status, as decisões aplicáveis com seus nomes, as dependências e, se houver interface, as telas. Em seguida, use as partes abaixo, sempre na mesma ordem. Inclua cada parte só quando houver conteúdo.

- **Comportamento** — os estados da jornada atendidos pela fatia, o que deve acontecer e o que vê quem faz a chamada. Inclua apenas as situações que justificam uma linha, como uma decisão de produto, uma condição de corrida ou uma falha que não pode deixar efeitos residuais. Em geral são quatro a seis linhas. Cada estado confirmado pelo usuário precisa de uma linha em alguma fatia ou de uma linha sob o índice identificando o código que já o trata. Um estado confirmado que não aparece em lugar nenhum revela uma lacuna que ainda dá tempo de detectar pela leitura. Se uma fatia posterior entregar o resultado de uma linha, diga qual.
- **Contrato** — uma linha para cada endpoint acrescentado ou alterado e os contratos que não usam HTTP.
- **Dados** — os registros criados ou alterados. Inclua apenas os campos e restrições que expressam uma decisão e explique o significado de cada um. Descreva cada registro na fatia que o cria.
- **Eventos** — indique o que a fatia emite e quais dados o evento transporta quando outra parte do sistema for consumi-lo.
- **Fluxo** — inclua apenas quando a fatia contiver uma decisão difícil de reverter. Use um diagrama de sequência com as camadas como participantes. Mostre a recusa, a leitura que pode falhar, a transação e o que acontece com a operação que perde a corrida sem deixar efeitos residuais. O diagrama e a tabela de comportamento devem apresentar as mesmas ramificações e os mesmos resultados.
- **Alternativas consideradas** — opções reversíveis que o leitor poderia sugerir, cada uma com a condição em que venceria. As de reversão cara ficam em Decisões-chave.
- **Em aberto** — os defaults assumidos nesta fatia e a questão completa da RFC, do spike ou do design indicado no status.

Quem escrever a spec da funcionalidade ainda precisará ler o código e fazer perguntas. Cabe à spec resolver dúvidas sobre nomes de métodos ou mensagens de erro. Uma dúvida sobre algo difícil de reverter indica que o design deixou uma decisão de fora.

**Uma fatia com interface identifica suas telas** pelo número ou nome usado no material entregue pelo designer. Toda tela desse material precisa estar associada a uma fatia. Uma tela sem fatia é uma omissão tão importante quanto um estado sem linha na tabela.

**Cite uma única vez, abaixo do índice, as convenções que se podem deduzir do código.** Identifique o registro que serve de exemplo, como em “todas seguem o padrão de Invoice”. Antes de citá-lo, abra esse registro. Um precedente citado de memória pode levar quem escreve a spec ao arquivo errado. Registros e rotas novos seguem as regras de nomenclatura do repositório. Escolher o nome de uma tabela é uma decisão difícil de reverter.

**Migração e rollout** só entram quando o produto já está em uso. Descreva o que acontece com as linhas existentes, o backfill, a ordem de deploy e o que uma versão antiga do aplicativo cliente mostrará até ser atualizada. Em produtos de uso regular, é aí que se concentra o risco técnico.

Antes de escrever cada passo, leia como o repositório realmente altera dados. Pode usar uma ferramenta de migração de schema, um script de execução pontual ou um job em segundo plano. Verifique se o mecanismo roda uma só vez ou pode ser repetido, se admite mudanças de dados além das de schema e o que as regras do projeto proíbem. Descreva cada passo de acordo com o mecanismo real. Pedir para “rodar o backfill de novo após o deploy” por meio de uma ferramenta que só executa cada migração uma vez fará o lançamento falhar. O que as regras proibirem vira uma pendência na tabela Em aberto e fica fora do procedimento.

**Antes de incluir qualquer diagrama, confira-o com o repositório e com o próprio documento.** A cardinalidade no diagrama de entidades precisa corresponder às referências opcionais descritas nas tabelas. Se uma transição estiver em aberto, o diagrama de estados precisa mostrá-la assim. No diagrama de sequência, encerre cada ramificação no ponto em que a requisição termina segundo a tabela. Uma chamada inexistente, uma cardinalidade errada ou um estado que o código não alcança podem parecer restrições reais quando desenhados. As pessoas tendem a confiar mais depressa em imagens do que na prosa.

Use Mermaid por padrão. Ele permite revisar o diff e renderizar o diagrama onde o documento está. Se a tela já estiver desenhada, inclua o link e nunca a redesenhe. Quase não deve haver código. Só inclua um valor literal quando o próprio valor for a decisão, como um valor de enum, um caminho ou o formato de uma resposta.

### Quando parar de decidir

Classifique cada pergunta restante por impacto e clareza. Use a matriz como critério de parada. Encerre quando todas as perguntas couberem em uma das quatro células.

| Impacto | Há clareza | Falta clareza |
| --- | --- | --- |
| **Alto** | Decida. Registre a solução, a alternativa e o que mudaria a escolha. | **Não decida.** Encaminhe para uma RFC ou, se só for possível responder construindo, para um spike. |
| **Baixo** | Registre em uma linha. | Adote um default razoável, registre-o e decida durante a implementação. |

A célula superior direita é a mais fácil de desrespeitar porque decidir dá a sensação de progresso. Uma escolha de grande consequência que ninguém entende com clareza é justamente a que não se deve resolver em uma conversa. Encaminhá-la para uma RFC cumpre o objetivo da investigação.

**Prefira um spike a uma RFC** quando faltar um conhecimento que só a construção pode produzir. Por exemplo, talvez seja preciso verificar se o fornecedor se comporta daquela maneira ou se a abordagem tem desempenho suficiente nesse volume. Registre a pergunta, o que muda com cada resposta e quando encerrar o spike. Sem uma condição de parada, ele vira a própria implementação.

**Precisa de design** é o terceiro encaminhamento e o mais fácil de esquecer. Para uma API, o planejamento pode começar logo após as decisões da descoberta. Para uma tela, alguém precisa desenhá-la entre essas duas etapas. O plano pressupõe que isso já aconteceu e aponta para o material visual, sem inventá-lo. Quando o planejamento depender do design, diga quais telas precisam ser desenhadas e quais estados da jornada o desenho precisa contemplar. Incorpore os desenhos a **este documento** por meio de um link ou caminho em Referências, citado na tabela de comportamento da fatia. Nunca deixe essa informação em um briefing separado ou em um PDF que quem planeja não abrirá.

Distribua os resultados da matriz onde o leitor procurará por eles. As decisões de reversão cara ficam em Decisões-chave. As reversíveis ficam nas alternativas da fatia. Os defaults, as RFCs, os spikes e as necessidades de design aparecem no status e nas questões em aberto da fatia. Registre também na tabela Em aberto tudo o que ainda exige ação de alguém. A coluna de status do índice de Fatias resume a matriz. Só com essa coluna e a tabela de pendências, o leitor deve conseguir distinguir o trabalho definido do que ainda está incerto.

Registre cada decisão no momento em que for tomada. Reconstruir as decisões no fim da conversa pode trocar o motivo real por uma justificativa inventada depois.

## Formato

Leia `references/document-format.md` quando for escrever o arquivo `.design/<name>.md`, após a confirmação do veredito ou o registro de um compromisso já assumido. Não carregue essa referência durante a entrevista. O conjunto e a ordem das seções do modelo são fixos. Os títulos seguem o idioma do documento. O modelo inclui as correspondências entre idiomas. Nunca traduza identificadores nem nomes de fatias.

## Antes da entrega

É fácil ler uma lista de verificações e não executar nenhuma. Por isso, as verificações estão divididas conforme quem pode fazê-las.

**1. Execute o validador.** Rode `python3 <skill-dir>/scripts/validate_design.py .design/<name>.md`. Substitua `<skill-dir>` pelo diretório que contém este `SKILL.md`. No Windows, onde `python3` pode ser o atalho da Microsoft Store, use `python` ou `py -3`.

O script confere as seções obrigatórias, as âncoras e a consistência das decisões e fatias entre índices, cabeçalho e seções. Verifica se cada fatia cita as decisões pelo nome, se a ordem respeita as dependências e se alguma fatia bloqueada aparece como clara. Também verifica se cada meta tem uma medição ao lado, se os códigos citados estão definidos na página, o número de fatias e o limite de palavras. Corrija todos os erros. Para cada aviso, corrija a causa ou esteja preparado para justificar a escolha em uma linha.

**2. Peça uma leitura independente.** Se o ambiente permitir, inicie um subagente ou abra uma sessão nova. Forneça apenas o documento e o repositório. Peça que identifique defeitos e dispense a elaboração de um plano. Solicite que procure afirmações contraditórias, diagramas que divergem das tabelas, referências que não consegue resolver, alegações que o repositório não sustenta e nomes usados antes de serem explicados.

Exija a citação das duas linhas em conflito, seja entre trechos do documento, seja entre o documento e um arquivo do repositório com o número da linha. Assim será possível conferir o achado. Verifique cada um antes de aceitá-lo, corrija o que se confirmar e rode o validador novamente. É difícil enxergar as contradições do próprio texto. Todos os rascunhos em que essa revisão foi testada tinham alguma. Se não houver leitor independente disponível, informe essa limitação na entrega.

**3. Responda às perguntas que exigem julgamento.**

- Uma pessoa consegue parar depois do Resumo e dizer o que será construído e o que custaria caro errar?
- Cada linha de comportamento, campo de dados e linha de contrato atende a pelo menos uma das duas perguntas da regra 2 de “O que entra no documento”?
- Duas linhas de comportamento prometem resultados diferentes para situações que o código não consegue distinguir, como uma nova tentativa e uma segunda requisição simultânea? Se sim, explique no design como distingui-las.
- Você abriu cada precedente citado? Consultou nesta sessão a documentação do fornecedor para cada comportamento do qual uma decisão depende?
- Conferiu no repositório cada afirmação do material de origem sobre o sistema atual antes de repeti-la? Inclua nessa conferência números de dashboards e alegações como “o campo já existe” ou “o código não verifica isso”.
- Toda pessoa citada aparece com seu papel? Cada coisa recebe o mesmo nome do início ao fim? Usar dois nomes para o mesmo registro ou um só nome para duas coisas diferentes confunde o leitor.
- Algum diagrama mostra como resolvida uma questão que a tabela Em aberto ou um spike indica como pendente?
- Alguma meta ou sinal mede um estado que, segundo outra regra, nunca pode ser registrado?

**Se o design tiver uma decisão de reversão cara ou alterar mais de um módulo, vale a pena simular a próxima etapa.** É a única verificação que encontra o que falta, como uma consequência que nenhuma fatia assume. As outras só encontram o que se contradiz. Peça a um agente novo que escreva a spec da primeira fatia usando apenas o documento e registre todas as perguntas que teria feito. Dúvidas sobre detalhes são esperadas na elaboração da spec. Uma pergunta sobre algo difícil de reverter ou uma contradição que o agente só conseguiu resolver por suposição indica um defeito no design.

**Saiba quando parar.** Cada leitor novo encontrará alguma coisa diferente. Esperar uma revisão sem nenhum achado prolonga a investigação indefinidamente. Pare quando todas as dúvidas levantadas na rodada sobre decisões difíceis de reverter já constarem da tabela Em aberto. O restante são detalhes da spec e ajustes de redação. Toda correção é uma nova edição. Depois de incorporar os achados, rode o validador e releia as linhas alteradas. Corrigir um trecho isoladamente é a origem mais comum da próxima contradição.

## Ordem de consulta das fontes

Siga rigorosamente esta ordem. Comece pelo código existente e pelas convenções, passe à documentação do projeto, depois à documentação da biblioteca e por fim à pesquisa na web. Se a dúvida persistir, sinalize a incerteza. Nunca invente uma API, um limite ou um comportamento.

**Consulte a documentação do fornecedor externo nesta sessão.** Para cada comportamento do qual uma decisão-chave depende, leia a documentação do próprio fornecedor e inclua a página em Referências. Não confie na memória. Procure avisos de que o caminho foi descontinuado, é legado ou deixou de ser recomendado para novas integrações. Um aviso assim transforma um detalhe em uma decisão a apresentar ao usuário. Se a documentação não responder à pergunta, encaminhe-a para um spike ou registre-a na tabela Em aberto. Nunca apresente uma suposição como fato. Dizer “não encontrei documentação para isso” é melhor do que inventar uma explicação plausível. Uma restrição inventada aqui pode eliminar uma opção que de fato estava disponível.

**Confira o que o material de origem afirma sobre o sistema.** Um documento de requisitos, um ticket ou uma apresentação é uma ótima fonte sobre o que as pessoas querem e uma fonte pouco confiável sobre o que o código faz hoje. Antes de repetir qualquer afirmação sobre o sistema atual, confronte-a com o repositório. Isso inclui o número atribuído a um relatório, a existência de um campo ou uma lacuna que o código supostamente deixa.

Se não for possível reproduzir no repositório o número citado, diga isso e atribua o valor ao material de origem, com a fonte. Quando o código contradisser a afirmação, baseie o design no código e registre a divergência. Muitas vezes, o problema a resolver acaba sendo menor ou diferente. Aplique o mesmo cuidado às evidências que você próprio levantou. Só conclua o que o código faz depois de ler todo o caminho de execução, incluindo verificações anteriores que talvez já impeçam aquele comportamento.

## Saída

Entregue o documento. Se a análise da Situação mostrar que não há o que investigar, entregue apenas o parágrafo com a recomendação. Nunca narre a fase. Siga as regras da entrevista ao perguntar. Na entrega, apresente as conclusões de forma direta e elimine texto de preenchimento e ressalvas vagas.

## Exemplos

### Exemplo 1 — Decisão em aberto

O usuário pergunta “Vale a pena adicionar um cache ao dashboard?”

1. Verifique a situação do projeto, se o produto já foi lançado e quais trabalhos estão em andamento. Pergunte apenas o que o repositório não esclarece.
2. Identifique o problema por trás de “precisamos de um cache”. Descubra quem é afetado, quanto custa hoje e o que acontece se nada mudar.
3. Diga qual número mudaria a decisão e busque esse número.
4. Percorra os estados relevantes da jornada. Apresente caminhos mais baratos do que construir o que foi proposto.
5. Apresente o veredito, pare e aguarde.
6. Após a confirmação, leia o repositório e compare duas soluções. Delimite as fatias e detalhe em cada uma o que muda, o fluxo, o schema, o contrato e as decisões. Escreva `.design/<name>.md` com base em `references/document-format.md`.

**Resultado esperado.** O documento de design traz o cabeçalho com o status, Resumo, Contexto e problema, Como saberemos que funcionou, Escopo, Como funciona, Decisões-chave, Em aberto e Fatias. Em Fatias, o índice mostra o status de cada uma. Cada fatia tem sua seção com a tabela de comportamento. Se o status for `recusado` (`declined`), o documento termina em Escopo.

### Exemplo 2 — Compromisso já assumido

O usuário diz “Já decidimos implementar a emissão de faturas. Me ajude a definir como isso vai funcionar”.

1. Para o Status do cabeçalho, registre a decisão, quem a tomou e quando. Não repita a etapa de aprovação do veredito.
2. Investigue na entrevista os estados da jornada e as evidências que ainda podem influenciar o desenho da solução.
3. Abra o repositório antes de propor qualquer opção. Compare duas soluções e estime o custo de cada uma neste projeto. Desenhe o fluxo do caminho crítico, a máquina de estados e o schema. Escreva `.design/<name>.md`.

**Resultado esperado.** O Status do cabeçalho indica quem assumiu o compromisso e quando. As seções Como funciona e Decisões-chave e todas as fatias estão preenchidas. Qualquer pessoa consegue planejar o trabalho sem ter participado da conversa.

### Exemplo 3 — Pedido para outra skill

O usuário pede “Divida este design doc em tarefas”. Não execute esta skill. Ela produz o documento que serve de entrada para o planejamento. Encaminhe o pedido para a etapa de planejamento, sem criar nenhum arquivo em `.design/` com esta skill.

## Falhas comuns

### Escolher a solução na segunda troca de mensagens

**Causa.** Alguém propôs uma solução antes do veredito e tratou o “pode ser” do usuário como uma decisão.

**Correção.** Pare e volte ao problema. Se já havia um compromisso, registre-o e pule a confirmação. Não crie uma segunda aprovação.

### Ficar sem justificativa para uma nova funcionalidade

**Causa.** Você aplicou perguntas de dor, como “o que quebra se não fizermos nada?”, a um problema de ausência ou de construção.

**Correção.** Ajuste as perguntas ao tipo de problema. Em caso de ausência, descubra o que as pessoas fazem no lugar. Em construção, pergunte o que fica parado e por que agir agora em vez de esperar pela próxima parte. A falta de uma medição não indica que o problema é pequeno.

### Deixar instruções de preenchimento no documento

**Causa.** O modelo foi copiado com as orientações entre `<` e `>` ainda no texto.

**Correção.** Substitua cada placeholder por um valor concreto ou omita a seção quando ela não se aplicar. Nunca deixe um título seguido de “N/A”.

### Perder as decisões de design entre detalhes da spec

**Causa.** A tabela de decisões cresceu até ter trinta linhas de mensagens de erro, remoção de espaços e ordem de classificação. A transação que realmente define a solução ficou escondida em uma célula. Faltam o fluxo e a máquina de estados. O schema ocupa uma linha.

**Correção.** Descreva em texto as decisões difíceis de reverter em Decisões-chave. Desenhe o caminho crítico na fatia responsável por ele. Identifique os registros e os campos que expressam decisões. Remova os valores literais que se podem deduzir das convenções do repositório. Cite a convenção uma vez abaixo do índice para orientar quem escreverá a spec.

### Agrupar por tipo de informação e dispersar cada fatia

**Causa.** Todos os fluxos ficaram em Fluxos, todas as tabelas em Schema, cada endpoint em Contrato, todas as escolhas em uma tabela de decisões e todas as perguntas no final. Cada seção está organizada, mas quem quer entender uma parte do trabalho precisa consultar cinco delas.

**Correção.** Delimite primeiro as fatias. Reúna em cada uma a tabela de comportamento, o fluxo, o schema, o contrato e as perguntas em aberto. Acima das fatias ficam só as informações que dizem respeito ao design como um todo, como o resumo, o funcionamento, as decisões-chave e a tabela de pendências, além do índice com o status de cada fatia.

### Repetir dez decisões oitenta vezes

**Causa.** A mesma transação aparece em Situação, na análise de soluções anteriores, duas vezes no desenho da solução e em duas decisões-chave. Ela volta a aparecer em Entrega, na tabela de comportamento, no diagrama da fatia, em um parágrafo abaixo dele, em uma observação geral, em uma linha da tabela de decisões e em uma nota sobre o schema. Cada seção parecia ter conteúdo próprio, mas todas repetiam a transação.

**Correção.** Dê a cada decisão um único lugar. Registre-a em Decisões-chave. A fatia cita o código e o nome. O diagrama mostra a decisão. O Resumo e as tabelas de índice apontam para ela sem explicá-la. Não a repita em nenhum outro lugar. Elimine a tabela de decisões por fatia, a observação geral e a lista do que será acrescentado ou alterado. Eram a origem das repetições.

### Entregar um documento completo que ninguém consegue ler

**Causa.** O texto começa com uma instrução para a ferramenta de planejamento e quatro tópicos no vocabulário da própria skill. Cada parágrafo acumula cinco fatos entre travessões e parênteses. As fatias citam “Decisão-chave 3” e um número de ticket, obrigando o leitor a procurar o significado fora da página. O diagrama do ciclo de vida fica na segunda fatia. As restrições ao lançamento estão espalhadas pelo escopo, por três fatias e pela bibliografia.

**Correção.** Abra com o cabeçalho de status e um Resumo que já permita ao leitor entender a proposta. Escreva um fato por frase. Formate listas e tabelas quando o conteúdo pedir. Cite cada decisão pelo nome. Reúna os diagramas gerais em Como funciona e use uma única tabela Em aberto. Mesmo que o documento fique mais longo, a leitura ficará mais rápida.

### Definir uma ordem incompatível com as dependências

**Causa.** Uma fatia grava um registro durante a transação, mas só a última fatia cria a tabela que o recebe. Lida separadamente, cada fatia parece correta.

**Correção.** Para cada fatia, verifique se tudo o que ela usa já existe quando chega a sua vez. Mova a criação da tabela para a primeira fatia que grava nela ou mude a ordem.

### Deixar uma lacuna implícita

**Causa.** Ninguém definiu sucesso e a seção foi removida. Uma meta exige “zero divergências”, mas nada no escopo mede divergências. O nome de uma pessoa aparece sem seu papel. Nenhuma fatia cita uma das telas entregues pelo designer.

**Correção.** Mantenha a seção e declare o que está indefinido. Crie uma linha na tabela Em aberto com a lacuna e o responsável pela decisão. O silêncio dá a impressão de que alguém já resolveu a questão. Uma linha explícita permite acompanhar a resolução.

### Escrever a spec dentro do design

**Causa.** As fatias foram escritas para que um agente pudesse implementar tudo sem fazer perguntas. Há tabelas de quinze linhas com tipo e nulabilidade das colunas, uma linha de comportamento para cada erro de validação, um mapeamento campo a campo e uma lista dos métodos existentes que cada fatia altera. Cada informação é verdadeira. O documento ficou com o dobro do tamanho previsto e ninguém o lê na reunião para a qual foi escrito.

**Correção.** Pergunte, a cada linha, se duas pessoas poderiam discordar daquele ponto e se mudá-lo depois teria efeito fora da equipe. Mantenha os registros e suas relações, os campos e respostas que expressam decisões e os fluxos que envolvem escolhas difíceis de reverter. Deixe o restante para quem escrever a spec da funcionalidade. Essa pessoa lerá o código atualizado e poderá fazer perguntas.

### Registrar uma verificação sem executá-la

**Causa.** O próprio autor revisou o documento com uma lista de perguntas. O cabeçalho dizia que o trabalho estava pronto para planejamento, embora uma pendência bloqueasse a primeira fatia. Uma fatia aplicava uma decisão que o índice não associava a ela. O diagrama de fluxo e a tabela de comportamento da mesma fatia davam respostas diferentes.

**Correção.** Execute o validador. Depois, peça a alguém que não participou da conversa para ler o documento. O script verifica a consistência mecânica. Um leitor independente consegue perceber contradições que escapam ao autor.

### Confiar na memória para descrever um fornecedor

**Causa.** Uma decisão se baseou no que o autor lembrava sobre um serviço externo. A documentação já classificava aquele caminho como legado. Outro comportamento afirmado no design nem sequer constava da documentação.

**Correção.** Para cada comportamento do qual uma decisão depende, leia a página do fornecedor, cite-a e procure avisos de descontinuação. O que a página não esclarecer vira um spike.

### Apenas reescrever o material recebido

**Causa.** Um documento de requisitos detalhado foi apenas parafraseado. O número de uso que ele citava virou evidência, embora os dados de origem não registrassem aquela dimensão. Os códigos de telas e perguntas apareceram sem definição. O design apontou uma lacuna que uma verificação anterior no código já resolvia.

**Correção.** Aceite o que o material diz sobre o que as pessoas querem. Confira primeiro no repositório o que ele diz sobre o sistema. Explique cada código na própria página ou deixe-o de fora.

### Escrever o plano dentro do design

**Causa.** Cada fatia lista arquivos a alterar, tokens de container, nomes de métodos, a ordem dos comandos `DELETE FROM` na suíte de testes e o tipo de união (union type) usado na tela.

**Correção.** Limite os identificadores a rotas, tabelas, colunas, classes e termos do glossário. O detalhamento abaixo desse nível cabe ao plano. O design descreve o que existirá. O plano descreve o que será feito.

### Incluir um diagrama que ninguém conferiu

**Causa.** O diagrama de entidades indica que todo lançamento no livro-razão tem uma Invoice. O código mostra que os lançamentos de Refund e Adjustment não têm Invoice.

**Correção.** Confira cada diagrama com o repositório antes de incluí-lo. As pessoas costumam confiar mais rapidamente em uma imagem do que em um texto. Por isso, um erro no diagrama custa mais.
