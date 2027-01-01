---
name: code-review
description: "Revisa as mudanças desde um ponto fixo (commit, branch, tag ou merge-base) em dois eixos: Standards (o código segue os padrões de código documentados neste repositório?) e Spec (o código corresponde ao que a issue ou especificação de origem pediu?). Roda as duas revisões em subagentes paralelos e as relata lado a lado. Use quando o usuário quiser revisar uma branch, um PR ou mudanças em andamento, ou pedir \"revise desde X\" ou \"review since X\"."
---

> Cópia de leitura em português de [code-review.md](../../build-review/references/code-review.md), versão do commit `43cbc9bf8`. Nenhuma skill a executa: para mudar o comportamento, edite o original.

Revisão em dois eixos do diff entre o `HEAD` e o ponto fixo fornecido para a funcionalidade aprovada:

- **Standards**: o código segue os padrões de código documentados neste repositório?
- **Spec**: o código implementa fielmente a issue ou especificação de origem?

Os dois eixos rodam como **subagentes paralelos**, para que um não contamine o contexto do outro; depois, esta skill reúne os achados. Inicie cada subagente com uma janela de contexto nova.

O contrato local da funcionalidade fornece o `plan.md` aprovado ou, quando não há plano, o `checks.md` com o `Intent` aprovado. Não é preciso nenhum setup do Matt nem skill do Matt instalada.

## Processo

### 1. Fixe o ponto de comparação

Use a base de diff fornecida para a funcionalidade (SHA de commit, nome de branch, tag ou merge-base). Se ela faltar ou for ambígua, explique a comparação proposta no idioma do usuário e pergunte; não presuma `main` em silêncio.

Defina o comando de diff uma vez: `git diff <fixed-point>...HEAD` (três pontos, para que a comparação seja contra o merge-base). Anote também a lista de commits com `git log <fixed-point>..HEAD --oneline`.

Antes de seguir, confirme que o ponto fixo existe (`git rev-parse <fixed-point>`) e que o diff não está vazio. Uma referência inválida ou um diff vazio deve falhar aqui, não dentro de dois subagentes paralelos.

### 2. Identifique a fonte da especificação

Use o `plan.md` aprovado, com `design.md` e `tasks.md` quando existirem. Quando a funcionalidade aprovada não tem plano, use o `Intent` aprovado e as afirmações fixadas em `checks.md`. Inclua os afastamentos aprovados e o glossário do projeto. Uma issue pode acrescentar contexto, mas não pode substituir nem mudar em silêncio essa autoridade aprovada. Se essa autoridade ou a aprovação real dela faltar, volte ao contrato local da funcionalidade; não pule o eixo Spec nem invente uma especificação.

### 3. Identifique as fontes dos padrões

Procure no repositório todos os arquivos que documentam como o código deve ser escrito. Quando `CODING_STANDARDS.md` ou `CONTRIBUTING.md` existir, ele precisa estar na lista.

Além do que o repositório documenta, o eixo Standards sempre leva a **base de smells** abaixo: um conjunto fixo de code smells de Fowler (_Refactoring_, cap. 3) que vale mesmo quando o repositório não documenta nada. Duas regras a limitam:

- **O repositório prevalece.** Um padrão documentado no repositório sempre vence; onde ele aprova algo que a base apontaria, suprima o smell.
- **É sempre uma questão de julgamento.** Cada smell é uma heurística com nome ("possível Feature Envy"), nunca uma violação objetiva. Como em qualquer padrão aqui, pule o que as ferramentas já impõem.

Cada smell diz *o que é* → *como corrigir*; compare-o com o diff:

- **Mysterious Name** (nome misterioso): uma função, variável ou tipo cujo nome não revela o que faz ou guarda. → renomeie; se nenhum nome honesto aparece, o design está confuso.
- **Duplicated Code** (código duplicado): a mesma forma de lógica aparece em mais de um trecho ou arquivo da mudança. → extraia a forma comum e chame-a dos dois lugares.
- **Feature Envy** (inveja de funcionalidade): um método que acessa os dados de outro objeto mais do que os seus. → mova o método para o objeto cujos dados ele inveja.
- **Data Clumps** (grupos de dados): os mesmos poucos campos ou parâmetros sempre andam juntos (um tipo querendo nascer). → junte-os em um tipo e passe esse tipo.
- **Primitive Obsession** (obsessão por primitivos): um primitivo ou uma string no lugar de um conceito do domínio que merece tipo próprio. → dê ao conceito o seu próprio tipo pequeno.
- **Repeated Switches** (switches repetidos): o mesmo `switch` ou a mesma cascata de `if` sobre o mesmo tipo se repete na mudança. → troque por polimorfismo ou por um mapa que os dois lugares compartilham.
- **Shotgun Surgery** (cirurgia de espingarda): uma única mudança lógica obriga edições espalhadas por muitos arquivos do diff. → reúna em um módulo o que muda junto.
- **Divergent Change** (mudança divergente): um arquivo ou módulo é editado por vários motivos sem relação. → divida, para que cada módulo mude por um só motivo.
- **Speculative Generality** (generalidade especulativa): abstração, parâmetros ou hooks acrescentados para necessidades que a especificação não tem. → apague; volte ao código direto até que uma necessidade real apareça.
- **Message Chains** (cadeias de mensagens): navegação longa, como `a.b().c().d()`, da qual quem chama não deveria depender. → esconda o percurso atrás de um método no primeiro objeto.
- **Middle Man** (intermediário): uma classe ou função que quase só repassa a chamada. → corte-a e chame direto o destino real.
- **Refused Bequest** (herança recusada): uma subclasse ou implementação que ignora ou sobrescreve a maior parte do que herda. → abandone a herança e use composição.

### 4. Inicie os dois subagentes em paralelo

Faça as duas chamadas de subagente juntas, em primeiro plano, e reúna os relatórios que elas devolverem.

Os dois recebem o mesmo ponto fixo resolvido e o mesmo `HEAD` de código que o Verificador, sem o relatório dele, sem o Handoff do autor e sem as conclusões um do outro. Registre o envio e o retorno deles no Handoff do `checks.md` existente. Cada relatório cita o `HEAD` revisado; nenhum código muda enquanto as três revisões de código rodam.

O **prompt do subagente Standards** deve incluir:

- O comando de diff completo e a lista de commits.
- A lista dos arquivos de padrões que você encontrou no passo 3, **mais a base de smells do passo 3** colada por inteiro (o subagente não tem outro acesso a ela).
- A instrução: "Relate, por arquivo ou trecho quando fizer sentido: (a) cada lugar em que o diff viola um padrão documentado, citando o padrão (arquivo + regra); e (b) qualquer smell da base que você notar, com o nome dele e o trecho citado. Separe violações objetivas de questões de julgamento: a quebra de um padrão documentado pode ser objetiva, mas os smells da base são sempre questão de julgamento, e um padrão documentado no repositório prevalece sobre a base. Pule o que as ferramentas já impõem. Menos de 1000 palavras."

O **prompt do subagente Spec** deve incluir:

- O comando de diff e a lista de commits.
- O caminho da especificação ou o conteúdo dela.
- A instrução: "Relate: (a) requisitos que a especificação pediu e que faltam ou estão parciais; (b) comportamento no diff que não foi pedido (scope creep); (c) requisitos que parecem implementados, mas cuja implementação parece errada. Cite a linha da especificação em cada achado. Menos de 1000 palavras."

A falta de um contrato aprovado interrompe esta revisão local; o subagente Spec é obrigatório.

### 5. Reúna os resultados

Apresente os dois relatórios sob os títulos `## Standards` e `## Spec`, literais ou com uma limpeza leve. **Não** misture os achados nem mude a prioridade deles, porque os dois eixos são separados de propósito (veja _Por que dois eixos_).

Termine com um resumo de uma linha: o total de achados por eixo e o pior problema _dentro de cada eixo_, se houver. Não escolha um único vencedor entre os eixos: essa é a repriorização que a separação existe para impedir.

Depois que o Verificador responder, guarde os dois relatórios sob esses títulos separados em `verification.md`, com o `HEAD` revisado de cada um. Depois de uma correção, mantenha os relatórios anteriores com o HEAD original deles e identifique os novos pelo novo HEAD. Não substitua, em nome do Verificador, os achados, o veredito nem o HEAD revisado dele. As [salvaguardas de revisão](../../implementar/references/local-review.md) locais levam os achados de todas as fontes para o índice único de Findings e exigem um contexto novo de Standards e um contexto novo de Spec depois de cada correção de código.

## Por que dois eixos

Uma mudança pode passar em um eixo e falhar no outro:

- Código que segue todos os padrões, mas implementa a coisa errada → **Standards passa, Spec falha.**
- Código que faz exatamente o que a issue pediu, mas quebra as convenções do projeto → **Spec passa, Standards falha.**

Relatar os dois separadamente impede que um eixo esconda o outro.

## Fonte e adaptações locais

Copiado de Matt Pocock, `skills/engineering/code-review/SKILL.md`, commit `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d` (MIT; veja a [LICENSE](../../build-review/LICENSE)), e traduzido para o português a partir de `build-review/references/code-review.md`. A dependência de setup e tracker e a busca da especificação usam este contrato aprovado; os metadados de envio e relatório e as correções usam o ciclo local de HEAD e Findings. Os dois contextos novos, a base completa de smells, as instruções dos prompts, a apresentação separada e a regra de não repriorizar seguem o texto de origem.
