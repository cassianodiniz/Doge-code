---
name: spec-doge
description: 'Desenvolvimento de funcionalidades guiado por especificação: fixa o que precisa ser verdade e deixa livre como construir. Um único plano revisado por um humano inclui critérios EARS, caminho, entidades, interface, portas de mão única, o que nunca pode acontecer e o comportamento de terceiros do qual o plano depende. Um subagente novo tenta quebrar o plano antes da aprovação. Depois vem a construção, uma fatia vertical por vez, cada uma com seu commit. Por fim, uma única revisão por um subagente novo e uma única passada de correção. Use quando o usuário disser "spec-doge", "planejar funcionalidade", "especificar funcionalidade", "construir este plano", "revisar este trabalho", "plan feature", "specify feature", "build this plan" ou "review this work". NÃO use para documentos de design sem ligação com uma funcionalidade, análise de decomposição de arquitetura ou trabalho que já tem lista de tarefas ou checklist para executar.'
disable-model-invocation: true
license: CC-BY-4.0
metadata:
  author: Tech Leads Club - github.com/tech-leads-club
  version: '3.4.0'
---

# spec-doge

Fixe o que precisa ser verdade. Deixe a construção livre. Faça alguém que não construiu olhar o resultado.

Tradução para o português da skill Tech Lead's Club - Spec, Lean (`tlc-spec-lean`), derivada de tlc-spec-driven 3.3.0 (Felipe Rodrigues), tlc-plan e tlc-implement.

```
┌───────┐   ┌────────────┐   ┌─────────┐
│ PLANO │ → │ CONSTRUÇÃO │ → │ REVISÃO │
└───────┘   └────────────┘   └─────────┘
 subagentes  fatia por        um subagente novo, depois
 tentam      fatia            uma passada de correção
 quebrar,
 depois um
 humano
```

A falha comum de um agente de programação é um requisito que nunca chegou ao trabalho, seguido da afirmação de que está tudo pronto. A maior parte disso se decide antes de qualquer código: uma decisão de produto que ninguém perguntou, uma frase do pedido que nenhum critério carrega, uma regra deixada onde nenhum teste alcança. Por isso, o esforço vai para um plano que um humano aprova e para um leitor que não escreveu o código. Não há divisão em tarefas, checklist de provas nem gate depois da construção: quem constrói pega as fatias do plano uma por vez, de ponta a ponta, e trabalha como achar melhor dentro de cada uma.

## Regras

Estas regras valem mesmo que nenhum arquivo de referência seja lido.

1. **Toda decisão de produto é perguntada antes de o plano ser apresentado**, com a sua recomendação. O mesmo vale para o que nunca pode acontecer. Uma premissa não serve para evitar uma pergunta. Um comportamento de terceiro do qual o plano depende é verificado (sandbox, teste, documentação ou o fornecedor por escrito) ou vira uma pergunta `blocks`; ele nunca é presumido em silêncio. Respostas não são a aprovação: o plano que as contém é apresentado de novo. A aprovação do usuário é escrita no `plan.md` como `**Approved**: <data> - user: "<palavras do usuário>"`. Nunca escreva uma aprovação que o usuário não deu.
2. **As regras rodam onde os testes do repositório alcançam.** O que muda um resultado, incluindo filtrar, buscar, ordenar e contar, fica em uma camada que os testes cobrem, e cada regra tem um teste que falha se a regra estiver errada. Os testes afirmam o que os critérios dizem, não o que o código por acaso faz. Um teste só muda junto com a afirmação que ele prova. Mudar um teste para fazer a suíte passar esconde a falha que ele existe para mostrar: pare e pergunte.
3. **Uma captura, um frame ou um site no ar que vem com o pedido é vinculante**, a menos que o usuário o tenha chamado de inspiração. Só o usuário muda uma fonte vinculante. Remover, renomear ou se afastar de algo que ela desenha é perguntado, registrado como decisão em `.specs/STATE.md` e listado em `## Differences from the source` do plano, com `Confirmed: y - AD-NNN`.
4. **A construção avança fatia por fatia.** A S1 vem primeiro, fina e de ponta a ponta: rota, regra, testes e tela. Depois, uma fatia por passada, cada uma com commit antes da próxima, e a mensagem diz a fatia e os critérios que ela fecha. Nunca construa primeiro uma camada para todas as fatias ([build.md](references/build.md)). **O trabalho só está pronto quando o commit foi feito**, os comandos de teste, build e lint do próprio repositório passam, a tela, se houver, foi usada em um navegador no tamanho de cada captura e uma única passada de correção encerrou a revisão. Mudança sem commit não está entregue.
5. **O revisor é um subagente novo, nunca o autor**, e a revisão sempre roda, uma vez por funcionalidade. Ele recebe o pedido, o plano e um prompt fixo, e decide sozinho como conferir. A única exceção é que ele compara cada captura como um inventário, linha por linha, com `same` ou `differs`. Ele procura comportamento errado, não testes fracos. Só é achado a corrigir o que um probe (teste ou requisição descartável) confirmou e cada linha `differs`; o resto é nota ([review.md](references/review.md)).
6. Um plano aprovado autoriza edições locais e commits locais. `git push`, deploy e mudanças em dados de produção exigem autorização explícita para aquela ação.
7. **Os arquivos guardam a execução; o chat não sobrevive a uma compactação.** Depois de uma compactação ou em uma sessão nova, releia este arquivo e a referência da fase atual e retome a partir dos arquivos ([memory.md](references/memory.md)). Registre cada coisa no seu lugar:
   - Cada resposta vai para `## Answers` do plano, literal, no mesmo turno em que chega.
   - O que o usuário define durante a construção vai para a linha `**Settled mid-build:**` do plano, nas palavras dele.
   - Uma escolha sua durante a construção que uma funcionalidade futura precisa seguir vai para `.specs/STATE.md` no momento em que você a faz.
   - A revisão vai para a linha `**Review:**` antes de ser enviada.
   - A passada de correção vai para a linha `**Fix pass:**` antes do commit dela.
8. **Um plano com escrita em sistema de terceiro ou com uma porta de mão única passa por uma tentativa de quebra antes de ser apresentado.** Porta de mão única é uma decisão cara de desfazer. Um subagente novo recebe o pedido, o plano e o prompt fixo de [plan.md](references/plan.md), e relata apenas achados críticos e altos; não haver nada crítico é uma resposta válida. É uma rodada só, antes das perguntas, e nunca uma segunda. Ela é registrada na linha `**Break the plan:**` do plano. Ela não substitui a revisão depois da construção.

## Artefatos

```
.specs/
├── STATE.md                    # registro de decisões (AD-NNN)
└── features/<feature>/
    ├── plan.md                 # problema, o que nunca pode acontecer, comportamento externo, Shape, Surface, portas, critérios; linhas de aprovação, definições, revisão, correção e quebra
    ├── captures/               # arquivos das fontes vinculantes
    └── review.md               # veredito e achados do revisor
```

Para uma mudança em menos de três arquivos, aproximadamente, e sem porta de mão única, pule o `plan.md`: pergunte as decisões de produto, construa e, mesmo assim, envie a revisão, com o pedido como única especificação ([review.md](references/review.md)).

## Fases

| Fase | O que produz | Referência |
| --- | --- | --- |
| Plano | problema, o que nunca pode acontecer, comportamento externo, Shape, Surface, portas e critérios; um subagente novo tenta quebrá-lo e depois vem a única parada para um humano | [plan.md](references/plan.md) |
| Construção | fatia por fatia, S1 primeiro: código e testes em todas as camadas, uso em um navegador quando há tela, um commit por fatia | [build.md](references/build.md) |
| Revisão | o veredito de um subagente novo, depois uma passada de correção e o relatório | [review.md](references/review.md) |

Decisões e retomada: [memory.md](references/memory.md).

## Scripts

Considere `<skill-dir>` o diretório que contém este `SKILL.md` e rode `python3 <skill-dir>/scripts/<name>.py`. Passe `--root` quando o diretório atual não for a raiz do projeto. Saída diferente de zero significa parar e corrigir. Rode o script em vez de lê-lo: as mensagens dele dizem o que mudar. No Windows, onde `python3` pode ser o atalho da Microsoft Store, rode `python` ou `py -3`.

| Quando | Comando |
| --- | --- |
| Antes de apresentar o plano e depois da rodada de quebra | `validate_plan.py <feature>` |
| Antes de cada commit, quando o repositório usa Conventional Commits ou não tem convenção | `check_commit.py --message "<msg>"`, que também aponta os arquivos não rastreados e o que vem depois do commit |
| Depois de editar um script ou o template do plano | `selftest.py` |

## Requisitos

| Precisa de | Para | Sem isso |
| --- | --- | --- |
| Python 3.8+ (só a biblioteca padrão) | `validate_plan.py`, `check_commit.py` | confira à mão o seu plano contra o template de plan.md e cada mensagem contra as regras de commit de build.md |
| subagentes | a rodada de quebra e a revisão | rode o prompt em uma sessão nova ou entregue-o ao usuário, e diga isso na linha do plano e no relatório |
| um navegador que o agente consiga controlar | usar a tela no tamanho das capturas | entregue os passos ao usuário |

## Saída

Produza o artefato; não narre a fase. Comece pelo veredito e diga as decisões com clareza. Nos artefatos, os títulos das seções ficam em inglês, o texto segue o idioma do projeto e os identificadores nunca são traduzidos.
