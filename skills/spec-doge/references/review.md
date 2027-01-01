# Revisão

Um leitor que não construiu, uma vez por funcionalidade, depois do último commit da construção. Ele decide sozinho como conferir; o prompt diz contra o que conferir e, no caso de uma captura, o formato da comparação: um inventário do que a captura desenha. Não há script nem segunda rodada.

## Envie a revisão

Preencha a linha `**Review:**` do plano com `sent at <hash curto do HEAD>`. Depois, inicie um subagente novo com o prompt abaixo: nunca você mesmo, nunca um que escreveu o código. Preencha os campos entre `< >`; cole o pedido do usuário literalmente, com as capturas listadas pelo caminho. Não acrescente nada seu: nenhum resumo do que você construiu, nenhuma pista de onde olhar.

`<spec>` é uma destas duas frases:

- com plano: `O plano aprovado é .specs/features/<feature>/plan.md, e as capturas de design que ele cita estão em .specs/features/<feature>/captures/.`
- sem plano: `Não há plano: a especificação é o pedido citado literalmente abaixo e as respostas do usuário às decisões de produto, citadas literalmente logo depois dele.`

```
Outra pessoa implementou uma funcionalidade em <caminho do repositório> (branch <branch>). O pedido
do usuário está citado abaixo. <spec> O trabalho é todo commit depois de <commit base>, mais o que
estiver sem commit.

Confira se o que foi construído faz o que o pedido e a especificação pedem. Decida sozinho como
conferir. No mínimo:
- leia o pedido, e cada resposta citada em `## Answers` do plano, frase por frase contra o que foi
  construído, e não só os critérios: uma cláusula de uma resposta vincula tanto quanto o pedido;
- para uma tela, abra o app rodando no tamanho de cada captura, leve-o a cada estado capturado e
  faça o inventário da captura: uma linha por coisa que ela desenha (cada texto, controle, ícone,
  cor, borda, alinhamento, altura de cada linha da interface e espaçamento, e o que cabe na janela), marcada `same` ou
  `differs`, com o que a tela rodando mostra no lugar. Uma diferença que a especificação aprova é
  anotada, não contada. Escreva as linhas na revisão, uma tabela por captura;
- leia com mais rigor o código onde o comportamento costuma dar errado: desfazer e reverter,
  dinheiro e arredondamento, limites, as regras do código existente que a mudança precisa manter e
  cada linha de `## Must never`, em todos os caminhos.

Procure comportamento errado, não testes fracos: não dê nota aos testes. Faça um único probe por suspeita
de que dinheiro, estoque ou dados se perdem ou são informados errado, de que algo é recusado quando
deveria passar ou passa quando deveria ser recusado, ou de que uma resposta citada foi descumprida.
Um probe é um teste ou uma requisição descartável, guardado em um diretório temporário fora do
repositório, com a entrada e o que ele devolveu. Não sonde mais nada. Uma
suspeita que nenhum probe confirmou, um teste fraco e qualquer coisa menor é nota.

Não mude o código, não faça commit e não mude os dados do app rodando nem nada fora do repositório,
exceto aquele diretório temporário. Para chegar a um estado que os dados não têm, simule a resposta
no navegador (stub) ou use uma cópia descartável do banco, e diga na revisão qual dos dois usou.

Escreva em .specs/features/<feature>/review.md, começando pela linha `verified_sha: <sha completo>`,
que é a saída de `git rev-parse HEAD` quando você começou. Responda com o mesmo conteúdo: o seu
veredito; `## Findings`, com cada problema que um probe confirmou, junto com o probe, e cada linha
`differs`; `## Notes`, com o resto, uma linha cada.

Ambiente
- Fique neste repositório; não mude a raiz do workspace.
- <como iniciar o app, as portas dele e qualquer outra cópia do app rodando ao mesmo tempo>
- Nada de git push.

O pedido do usuário:
<texto literal>
```

Sem subagentes, rode o prompt em uma sessão nova ou entregue-o ao usuário, e diga isso no relatório.

## Corrija uma vez

Leia o `review.md`. Corrija os `## Findings` em uma única passada, com as mesmas regras da construção: a menor mudança que faz o probe dar certo, e o probe vira um teste no repositório. Notas não são corrigidas; o relatório as lista.

Depois, escreva a linha `**Fix pass:**` no `plan.md`, quando houver um, e faça o commit. O valor é `done - <o que mudou>` ou `done - no changes needed`. Quando a passada fez commit de código, acrescente a linha `fix_pass_sha: <sha completo daquele commit>` abaixo de `verified_sha` no `review.md`; as linhas do revisor ficam como foram escritas. Um hook de pull request pode ler as duas: o código pode mudar entre elas, e nada pode mudar depois de `fix_pass_sha`.

Quem registra que a passada aconteceu é a linha, não um commit posterior; assim, uma revisão vazia também se encerra. Ela ainda termina com a construção em commit e a árvore limpa, incluindo o que o navegador do revisor deixou para trás.

Um achado em que a tela se afasta de uma captura vinculante, ou seja, toda linha `differs` do inventário, não é seu para manter: a captura é do usuário (regra 3). Corrija-o nesta passada ou, quando a correção exigir uma decisão (outro layout, mudança em uma tela compartilhada), pergunte ao usuário. Nunca o deixe como está com uma justificativa sua. Antes do commit, abra cada estado corrigido no tamanho da captura e confira você mesmo, mais uma vez, as linhas do inventário desse estado: uma correção que move um elemento costuma mover os vizinhos.

Qualquer outro achado que seja decisão de produto vai para o usuário; se você discordar de um desses outros achados, ele fica como está, com o seu motivo no relatório. Não há segunda revisão.

## Relatório

Comece pelo resultado: o que foi construído, os commits, o veredito da revisão, o que a correção mudou, o que ela não mudou e por quê. Um comando vermelho ou um achado não corrigido vem primeiro, nunca fica para o leitor descobrir.
