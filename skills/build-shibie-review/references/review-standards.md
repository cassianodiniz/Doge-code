# Critérios de revisão

Leia este arquivo na etapa 3. Ele define o que procurar em cada análise, o que excluir e quando aumentar a gravidade de um achado. Em todas as análises, procure identificar o máximo de problemas reais. Na verificação da etapa 4, priorize a precisão. Registre as suspeitas agora e descarte depois as que não se sustentarem.

## Análise A. Correção e lógica

Só aponte uma falha se conseguir rastrear no diff o caminho que leva ao erro e identificar a entrada ou o estado que o provoca.

Procure os seguintes problemas.

- Uma condição que deveria permanecer verdadeira foi violada. Por exemplo, um novo chamador descumpre o contrato de uma função ou uma função alterada deixa de cumprir o que prometia.
- Uma falha sem tratamento causa perda de dados ou deixa uma atualização pela metade.
- Um cálculo erra por uma unidade ou trata incorretamente um limite que o sistema de fato pode atingir.
- A ordem de operações assíncronas está errada. Pode faltar um `await` onde a sequência importa, ou uma promise pode ficar sem tratamento e falhar sem que ninguém perceba.
- Operações concorrentes sobre um estado mutável compartilhado podem se intercalar de uma forma concreta que produz um resultado incorreto.
- O código silencia uma falha que o chamador precisa conhecer.
- Um recurso deixa de ser liberado quando ocorre um erro.

Exclua entradas que o sistema não pode produzir, estados já impedidos pelo código anterior e especulações sobre mudanças futuras. Se você não consegue identificar a entrada que dispara a falha, descarte o achado.

## Análise B. Segurança

Só aponte uma falha introduzida por esta PR quando a confiança de que ela é de fato explorável for superior a 80%. Registre problemas de segurança preexistentes apenas no resumo, como 🟣. Nunca os publique nas linhas do código.

Examine as seguintes categorias.

- Injeção de SQL, comandos, templates ou NoSQL, entidades XML externas (XXE) e acesso indevido a caminhos (path traversal).
- Falhas de autenticação e autorização, como controles contornados, elevação de privilégios, problemas de sessão e uso indevido de JWT.
- Criptografia e segredos, incluindo credenciais fixas no código, algoritmos fracos, geração aleatória defeituosa e validação de certificados desativada.
- Exposição de dados pessoais identificáveis ou segredos de alto valor em logs e de dados sensíveis em mensagens de erro ou URLs.
- Desserialização insegura ou SSRF em que o atacante controla o host ou o protocolo.

### Exclusões obrigatórias

Nesta análise, nunca reporte os itens abaixo.

1. Negação de serviço ou esgotamento de recursos de qualquer tipo, incluindo memória, CPU, descritores de arquivos e limites de requisições.
2. Segredos armazenados em disco que estejam protegidos nos demais aspectos. Esse tema pertence a outro processo.
3. Falta de validação de entrada em campos sem impacto demonstrado na segurança.
4. Ausência de medidas adicionais de proteção. Para apontar uma vulnerabilidade, demonstre uma falha concreta e explorável. A ausência de uma boa prática é insuficiente.
5. Condições de corrida ou ataques de temporização apenas teóricos. Só reporte uma condição de corrida se ela causar um problema concreto.
6. Dependências desatualizadas com vulnerabilidades em geral. Há uma exceção quando a pesquisa da etapa 2 encontra um aviso real que afeta a versão exata adicionada ou fixada pela PR. Nesse caso, cite a URL do aviso como evidência externa.
7. Problemas de segurança de memória em linguagens com proteção de memória (Rust, Go, JS/TS, Python, Java). Exclua estouros de buffer quando a linguagem os tornar impossíveis.
8. Arquivos usados apenas em testes e fixtures.
9. Falsificação de entradas de log por meio de dados sem sanitização nas linhas do log.
10. SSRF em que o atacante controla apenas o caminho e não tem controle sobre o host ou o protocolo.
11. Conteúdo controlado pelo usuário que chega a prompts de IA.
12. Injeção de expressões regulares e negação de serviço por expressão regular.
13. Achados em arquivos de documentação.
14. Ausência de logs de auditoria.

### Premissas desta análise

1. Considere confiáveis as variáveis de ambiente e as opções da linha de comando. Descarte ataques que dependam de controlá-las.
2. Presuma que UUIDs são imprevisíveis e dispensam validação.
3. Considere seguro registrar URLs. Aponte o registro de segredos de alto valor em texto aberto.
4. Presuma que React e Angular escapam a saída por padrão. Só aponte XSS por meio de `dangerouslySetInnerHTML`, `bypassSecurityTrustHtml` ou mecanismos inseguros equivalentes.
5. Para problemas da web com muitos falsos positivos (tabnabbing, XS-Leaks, prototype pollution, redirecionamentos abertos), exija confiança extremamente alta e um caminho de exploração rastreado.

## Análise C. Estrutura e manutenção

Aprofunde esta análise. Não pare em "isto poderia ser um pouco mais limpo". Procure uma maneira de reorganizá-lo que preserve o comportamento e simplifique tanto a implementação que a solução pareça óbvia depois de pronta. Quando houver um caminho para eliminar a complexidade em vez de reorganizá-la, defenda esse caminho com firmeza. Código que funciona e deixa a base de código mais bagunçada não ganha passe livre por funcionar.

### Critérios

1. **Simplificação pela forma de abordar o problema (code judo).** Para cada mudança relevante, pergunte se outra forma de modelar o problema eliminaria fluxos inteiros, funções auxiliares, modos de operação ou camadas. Uma refatoração que desloca a complexidade sem reduzir o número de conceitos que o leitor precisa manter em mente não é uma melhoria.
2. **Tamanho dos arquivos.** Se a PR levar um arquivo de menos de 1.000 linhas para mais de 1.000, trate a mudança, em princípio, como um bloqueio por qualidade. Antes de cruzar esse limite, prefira extrair funções auxiliares, subcomponentes ou módulos. Abra exceção apenas quando houver uma justificativa estrutural convincente e o arquivo continuar claramente organizado.
3. **Crescimento de código espaguete.** Condicionais improvisadas, casos especiais espalhados e ramificações pontuais em fluxos sem relação com a mudança indicam problemas de projeto. Trate-os como tal. Separe a lógica em uma abstração própria, uma máquina de estados, um objeto de política ou um módulo, sem emaranhar o fluxo existente.
4. **Prefira o comportamento explícito.** Aponte mecanismos genéricos que escondem premissas simples sobre o formato dos dados, wrappers superficiais, abstrações que devolvem o que recebem e funções auxiliares que apenas repassam chamadas sem aumentar a clareza. Comportamentos frágeis ou difíceis de explicar prejudicam a qualidade mesmo quando funcionam.
5. **Tipos e limites.** Questione campos opcionais sem necessidade, `unknown`, `any` e excesso de conversões de tipo quando um contrato mais claro resolveria o problema. Um valor alternativo que disfarça em silêncio uma condição mal definida indica que o contrato precisa ser explícito.
6. **Camada responsável e reaproveitamento.** Procure regras específicas de uma funcionalidade em fluxos compartilhados, detalhes de implementação expostos por APIs e funções auxiliares que duplicam uma utilidade já existente. Esses desvios se acumulam na arquitetura. Leve a lógica ao pacote, serviço ou módulo que já responde por aquele conceito.
7. **Coordenação e atomicidade.** Procure operações independentes executadas em sequência sem motivo e atualizações relacionadas que podem deixar o estado parcialmente alterado. Se houver uma estrutura mais simples e evidente, aponte a complexidade evitável na coordenação das operações. Não faça micro-otimizações.

### Perguntas para cada mudança relevante

- Existe uma forma muito mais simples de formular o problema? Dá para reduzir o número de conceitos, ramificações ou camadas?
- A mudança melhora ou piora a arquitetura local? Um módulo coeso ganhou mais dependências, passou a manter mais estado ou ficou mais difícil de percorrer?
- A lógica está no arquivo e na camada certos? Condicionais repetidas indicam a falta de um modelo ou de uma função auxiliar?
- A abstração justifica sua existência ou apenas envolve outra chamada?
- O diff introduziu conversões de tipo, campos opcionais ou estruturas improvisadas que escondem a condição que deveria ser sempre verdadeira?

### Escale agressivamente ao identificar

- Uma implementação complicada em que uma reformulação mais limpa eliminaria categorias inteiras de complexidade.

- Um arquivo ultrapassa 1.000 linhas por causa da PR.
- Novas condicionais entram em fluxos sem relação com a mudança. Booleanos de uso pontual, modos que admitem `null` ou flags complicam o fluxo existente.
- Módulos de uso geral recebem regras de uma funcionalidade específica.
- Um trecho de lógica é copiado quando poderia virar uma função auxiliar. Uma função nova repete outra que já é o padrão do projeto.
- Uma função já sobrecarregada recebe no meio do fluxo o tratamento de um caso muito específico.
- Uma ramificação "temporária" tende a virar dívida permanente.
- Operações assíncronas independentes são executadas em sequência quando o paralelismo simplificaria o código.

### Correções preferidas, das mais amplas às mais pontuais

Elimine uma camada intermediária dispensável. Repense a representação dos estados para eliminar condicionais, indo além de agrupá-las em um único lugar. Redefina as responsabilidades dos componentes para que a funcionalidade seja uma extensão natural de uma abstração existente. Incorpore os casos especiais a um fluxo padrão mais simples.

Substitua cadeias de condições por um modelo tipado ou por um mecanismo explícito de despacho. Divida arquivos grandes em módulos com responsabilidades específicas. Separe a coordenação das operações das regras de negócio. Una ramificações duplicadas. Remova wrappers que não esclarecem a intenção. Reaproveite a função auxiliar de referência. Explicite os contratos de tipos para simplificar o fluxo de controle.

Se o problema for estrutural, uma sugestão de trocar um nome é insuficiente. Quando houver uma ideia plausível muito mais simples, não se contente em polir uma ideia complicada.

### Critério de aprovação desta análise

Trate os casos abaixo como bloqueios em princípio, a menos que a pessoa responsável pela PR os justifique.

- Complexidade desnecessária que uma reformulação viável eliminaria.
- O cruzamento do limite de 1.000 linhas.
- Ramificações improvisadas que complicam um fluxo existente.
- Verificações de uma funcionalidade espalhadas pelo código compartilhado.
- Uma abstração ou um wrapper sem necessidade, ou um contrato que exige muitas conversões de tipo.
- Uma função auxiliar duplicada ou uma regra na camada errada quando já existe um lugar claro para ela.

### Ordem de prioridade no relatório

1. Regressões estruturais.
2. Oportunidades perdidas de simplificar muito a solução.
3. Aumento do emaranhado de código e das ramificações.
4. Problemas de limites, abstrações e contratos de tipos.
5. Tamanho e divisão dos arquivos.
6. Modularidade.
7. Legibilidade.

Se houver qualquer achado dos níveis 1 a 4, omita todas as observações menores de pouco valor.

## Análise D. Excessos de código gerado por IA e comentários inúteis

Agentes de IA podem deixar código desnecessário no projeto. Esses excessos se acumulam. Cada comentário inútil ou camada defensiva incentiva a próxima pessoa ou agente a repetir o padrão.

### Comentários a remover

Um comentário deve explicar **por que** o código foi escrito daquela forma, como uma restrição, uma escolha entre alternativas ou um motivo pouco evidente. Também pode explicar **como** algo funciona quando o mecanismo é realmente difícil de entender. Se o comentário apenas narra o que a linha seguinte faz, peça a remoção.

Aponte os casos abaixo.

- Comentários que repetem o código (`// increment counter`).
- Narração do trabalho ou histórico de alterações (`// changed from X to Y`, `// new function added`, `// updated logic`).
- Docstrings desproporcionais em funções auxiliares privadas triviais, como três linhas de documentação para um getter de uma linha.
- Código comentado. Remova-o, pois o Git preserva o histórico.
- Comentários TODO sem indicação de responsável ou referência a uma issue.
- Faixas de comentários que separam seções em arquivos curtos.
- Comentários que destoam do estilo do arquivo, como blocos extensos de JSDoc em um projeto com poucos comentários de linha.

### Código desnecessário

Procure blocos `try/catch` defensivos em fluxos internos confiáveis nos quais a falha deveria se propagar, conversões para `any` ou equivalentes usadas apenas para silenciar o verificador de tipos, aninhamento profundo que retornos antecipados resolveriam e verificações de nulos em estados que o código anterior já impede. Aponte também ramificações mortas, parâmetros reservados "para depois" (YAGNI), abstrações especulativas com uma única implementação e opções de configuração para valores que nunca mudam.

Prefira alterações pequenas e focadas. Preserve o comportamento, exceto ao corrigir um defeito claro.

## Análise E. Afirmações na descrição da PR

Verifique com evidências cada afirmação específica da PR, como "corrige X", "melhora o desempenho" ou "evita a condição de corrida".

1. Reformule a afirmação de modo que seja possível demonstrar que está errada. Indique a condição, o comportamento esperado e, se houver uma medida, o limite quantitativo.
2. Procure na PR um teste que falhe sem a alteração e passe com ela, uma reprodução, um benchmark ou um link para uma issue com passos para reproduzir o problema.
3. Se a evidência sustentar a afirmação, encerre a verificação sem registrar achado.
4. Na ausência de evidência: o achado é uma pergunta que a solicita (🟠 quando o risco justificar, 🟡 caso contrário), nunca uma afirmação de que a alegação é falsa. Por exemplo, "A descrição diz que a condição de corrida foi corrigida. Qual teste cobre essa sequência de operações concorrentes?"
5. Nunca escreva "verificado" ou "confirmado" sobre uma afirmação cuja evidência você não rastreou.

## Análise F. Verificações contornadas, duplicação e gambiarras

Procure código que evita uma verificação, reimplementa uma solução existente ou disfarça um improviso como solução definitiva. Comece pelas ocorrências detectadas por [`scan_bypasses.py`](../scripts/scan_bypasses.py) na etapa 1. Avalie cada uma e procure também os casos que expressões regulares deixam escapar.

### Verificações contornadas

- Diretivas de supressão sem justificativa e link para uma issue ao lado (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# noqa`, `# type: ignore`, `pylint: disable`, `rubocop:disable`, `@SuppressWarnings`, `nolint`, `biome-ignore`).
- Testes evitados para a CI passar (`.skip`, um `.only` esquecido, `xit`, `@pytest.mark.skip` sem motivo).
- Asserções removidas ou afrouxadas para fazer passar um teste que falhava.
- Captura ampla de exceções que silencia uma falha que o chamador precisa conhecer.
- Verificação de TLS desativada (`rejectUnauthorized: false`, `verify=False`, `InsecureSkipVerify`).
- Recursos que contornam o verificador de tipos, como `as any`, uma conversão dupla `as unknown as X` ou uma asserção de valor não nulo que esconde a possibilidade real de um nulo.
- Hooks ignorados em scripts (`--no-verify`).
- Desvios que dependem do ambiente, como `if (process.env.CI) return`, e alteram o comportamento do código só para passar em uma verificação.

Aceite uma supressão apenas quando o motivo e a referência a uma issue estiverem ao lado dela. Uma supressão sem justificativa é um achado 🟡 ou 🟠. Quando o desvio esconde um defeito real, atribua a ele a gravidade do defeito. Isso pode chegar a 🔴 em fluxos financeiros, de autenticação ou de dados.

### Duplicação

Procure blocos copiados e colados, funções quase idênticas à função de referência do projeto (critério 6 da análise C), validações, expressões regulares, constantes ou mapeamentos reimplementados em outro lugar e definições paralelas de tipos ou esquemas que tendem a divergir.

Ao propor a correção, indique onde a lógica deve ficar. Extraia o trecho para o módulo já responsável por ele ou reutilize o que existe. Para demonstrar duplicação, cite os dois locais no formato `file:line`. Uma única localização sustenta apenas uma suspeita.

### Gambiarras, hacks e jeitinhos

Procure os seguintes sinais.

- Números ou strings sem nome que codificam uma regra de negócio.
- Uso de `sleep` ou timeout para sincronizar operações. Um atraso não oferece a garantia de um mecanismo de exclusão mútua.
- Novas tentativas para contornar uma falha determinística.
- Monkey patching ou reflexão para acessar detalhes privados de implementação.
- Lógica baseada em strings quando já existe um tipo ou enum, como interpretar o texto de mensagens de erro ou escolher um fluxo pelo nome da classe.
- Edições manuais de arquivos gerados.
- URLs, caminhos ou premissas sobre o ambiente fixados no código.
- Soluções "temporárias" sem responsável, issue ou condição que determine até quando serão usadas.

Uma simplificação deliberada e identificada é uma decisão de engenharia. Registre "deixe X de fora por enquanto e acrescente quando Y acontecer", com responsável e issue. Sem esse registro, aponte o problema. Quem ler o código depois precisa saber se o limite foi escolhido de propósito ou passou despercebido.
