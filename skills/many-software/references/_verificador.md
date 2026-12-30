# Verificação

> Cópia de leitura em português de [verify.md](../../implementar/references/verify.md), versão do commit `43cbc9bf8`. Nenhuma skill a executa: para mudar o comportamento, edite o original.

Uma rede de segurança que melhora o trabalho, não uma auditoria dele. Um script resolve o que dá para resolver de forma mecânica; um subagente novo, o Verificador, julga o resto e tira e julga as fotos das telas. Ela roda na conclusão e, de novo, do zero, depois de cada correção de código. A revisão inicial é `**Fixes**: 0`; depois dela, há no máximo três iterações de correção de código e nova revisão.

## O autor não é o verificador

**Sempre ativa, nunca oferecida: uma por conclusão de funcionalidade.** O Verificador roda uma vez, depois do último commit da funcionalidade, como um gate de qualidade independente que o orquestrador inicia automaticamente. Ele roda de novo, do zero, depois de cada correção de código. NÃO pergunte ao usuário se deve rodar a validação; ela é obrigatória.

**Autor ≠ Verificador:** o agente (ou worker) que escreveu o código e os testes é o autor. O Verificador é um subagente novo que o orquestrador inicia depois do commit final. Ele não herda o contexto, o modelo mental nem as suposições do autor. É essa separação que torna o gate confiável. As notas do autor em `## Handoff` do `checks.md` carregam aquele raciocínio; por isso, o Verificador lê as afirmações e as provas, não o Handoff.

**O que o Verificador recebe:**

- o `plan.md` da funcionalidade (`## Criteria` = fonte da verdade)
- `checks.md` e `proofs.md`
- `design.md` e `tasks.md`, quando existirem
- o diff do git da funcionalidade (limitado à branch ou ao intervalo de commits dela)
- os arquivos de teste no escopo
- este arquivo, como checklist de operação

**O que o Verificador faz (processo completo abaixo):**

1. **Conferência de cobertura ancorada no plano:** refaz a cobertura do zero, na regra "evidência ou zero": cada critério rastreado até `file:line` + a expressão da asserção. Para cada critério coberto, confirma que o valor afirmado pelo teste corresponde ao **resultado esperado definido no plano**, não só que existe uma asserção. Onde o plano não define um resultado preciso, aponta uma **lacuna de precisão** (spec-precision gap) em vez de aprovar em silêncio.
2. **Sensor de discriminação:** injeta uma pequena falha de comportamento (inverter uma condição, mudar um valor de retorno, deslocar um limite em uma unidade (off-by-one), remover um efeito colateral exigido) em uma **área isolada** (um `git worktree` temporário ou cópias temporárias de arquivos, nunca `git stash`). Roda ali os testes relevantes, confirma que eles FALHAM (matam o mutante), descarta a área isolada e verifica que o `git status --porcelain` da árvore real é igual ao de antes do sensor. A profundidade depende do risco: leve (1 a 3 mutações) para funcionalidades comuns; ampliada (≥5 mutações ou ferramenta completa de mutação) para caminhos P0 ou críticos. Mutantes que sobrevivem viram achados.
3. Aplica a **regra de payload e conjunção:** confere que os campos do payload são afirmados pelo valor ou estado, e não só que a chamada ocorreu.
4. **Escreve o relatório persistido** em `.specs/features/[feature]/verification.md`: PASS/FAIL, evidência por critério (`file:line` + asserção + resultado do plano), resultado do sensor (morto ou sobrevivente por mutação), resultados de saída do gate e intervalo de diff ou commits.
5. **Devolve um veredito curto no chat** ao orquestrador.
6. **NÃO** escreve, modifica nem corrige código ou testes. A árvore de trabalho real nunca é mutada; as mutações do sensor e os exemplos próprios rodam só na área isolada.

**Tratamento de falhas:** o orquestrador põe as lacunas, em ordem de gravidade, no plano de correção (passo 8) para o sim do usuário. O executor escolhido as constrói e, depois, um Verificador novo é iniciado, exceto quando a correção muda só arquivos de teste ([local-review.md](../../implementar/references/local-review.md)). Este ciclo de corrigir e verificar de novo tem no máximo **3 iterações**. Se restarem lacunas depois de 3 iterações, leve ao usuário.

**Alternativa sem subagentes:** quando um único agente executa a funcionalidade inteira, rode este arquivo como uma passada independente, com olhos novos, em uma sessão nova. Releia do zero o `plan.md`, o `checks.md` e o diff, aplique "evidência ou zero", rode a conferência ancorada no plano e o sensor de discriminação, escreva o arquivo do relatório com `Verifier: self-verified (degraded - no sub-agent)` e, depois, rode o gate abaixo; ele sinaliza a revisão degradada.

**Nível do modelo:** o Verificador nunca é do nível mais barato; um Verificador fraco anula o gate autor ≠ verificador.

## A rodada

1. Quem constrói roda `python3 <spec-plan>/scripts/check_proofs.py <feature>` no `HEAD`. O script roda cada grupo `Run` e cada prova avulsa uma vez, um por vez, encontra a linha de cada check na saída do grupo, roda o build, confere o `walk` e escreve o `proofs.md` com o fim da saída de cada execução. Uma linha vermelha é de quem constrói, para corrigir antes de qualquer outra coisa. Uma prova `browser` não é julgada ali: o Verificador a fotografa (passo 6b).
2. Pelo `/build-review` local, quem constrói inicia o Verificador novo e os papéis Standards e Spec, também novos. Todos os revisores leem o mesmo `HEAD` de código. O envio cita a funcionalidade, os arquivos e o intervalo do diff, sem dizer aos revisores o que aceitar. Cada um entra na linha `**Dispatched:**` de `## Handoff` do `checks.md` antes de ser enviado. Quem retoma a construção depois de uma compactação espera a revisão já enviada para aquele `HEAD` de código que ainda não devolveu relatório, em vez de enviar outra. Um relatório mais antigo não conta.
3. Quem constrói corrige os achados dentro do escopo aprovado, registra os commits que os fecham e roda de novo `check_proofs.py <feature>` antes de encerrar os reparos.
   - Em uma correção de código, aumente `**Fixes**` e inicie um Verificador novo, do zero, no `HEAD` corrigido, com a contagem, os achados anteriores e os commits que os fecharam como fatos, não como a avaliação do autor. O novo Verificador julga a árvore corrigida real, tira as fotos de novo e mantém em `verification.md` os achados anteriores e os registros de fechamento.
   - Repita só até `**Fixes**: 3`; as falhas restantes vão para o usuário antes de qualquer quarta correção. Não zere a contagem ao retomar nem troque uma revisão nova por provas verdes.
   - Um commit restrito a evidências em `.specs/` precisa de provas atuais, não de uma nova revisão de código. Uma correção que muda só arquivos de teste segue [local-review.md](../../implementar/references/local-review.md), "One fix plan in the Findings index".

---

## Processo

### 1. Confira os checks concluídos

Percorra o `checks.md`:

- [ ] Todos os checks C1..Cn marcados como feitos?
- [ ] Algum bloqueado ou parcial?

### 2. Conferência dos critérios de aceitação ancorada no plano

Para cada critério de aceitação em `## Criteria` do `plan.md`, o Verificador refaz do zero o **resultado esperado definido no plano** e confirma que a asserção real do teste corresponde a ele:

```markdown
### S1: [Título da fatia]

**Acceptance Criteria**:

| Criterion (WHEN X THEN Y) | Plan-defined outcome | `file:line` + assertion expression | Result |
| ------------------------- | -------------------- | ---------------------------------- | ------ |
| WHEN [X] THEN [Y]         | [valor ou estado preciso do plano] | `path/to/test.ts:42` - `expect(result.field).toBe(expected)` | ✅ PASS / ❌ GAP / ⚠️ Spec-precision gap |
```

**Regras:**

- Onde o plano define um resultado preciso (código de status, valor de campo, mensagem de erro ou estado específico), a asserção do teste PRECISA mirar exatamente esse resultado; não basta existir uma asserção.
- Onde o plano NÃO define um resultado preciso, marque **⚠️ Spec-precision gap** e aponte no relatório. NÃO aprove em silêncio uma asserção vaga.
- Evidência ou zero: um critério sem citação `file:line` conta como NÃO coberto.

**O teste de cada check.** Para cada check, abra o teste que a prova dele seleciona: aquele cuja linha a prova `run` cita, ou o que o filtro de uma prova avulsa escolhe. Julgue se ele falharia caso a afirmação fosse falsa: o teste precisa conferir o valor que o check exige, nos casos que o check cita e na camada em que ele está. Escreva uma linha de `## Checks` por check. Um `no` é um achado: o teste passa sem sustentar o critério dele. Para uma prova `walk` aprovada, julgue a visita registrada em vez do nome de um teste; uma prova `browser` é julgada pela sua foto no passo 6b.

### 3. Confira os casos extremos

A partir dos critérios IF/THEN do plano (casos extremos):

- [ ] [Caso extremo 1] tratado corretamente
- [ ] [Caso extremo 2] tratado corretamente

**Exemplos próprios.** Para duas regras que o plano declara com exemplos, tente um valor que nem o plano nem os checks citam: o outro lado de um limite, um conjunto vazio, um conjunto grande. Rode cada um na mesma área isolada do sensor (passo 5), nunca na árvore real, como um teste descartável ou uma requisição. Uma regra que quebra com o seu valor é um achado.

### 4. Rode o gate de build (OBRIGATÓRIO)

Rode você mesmo todas as suítes da tabela **Gate Check Commands** aprovada no plan.md (ou no checks.md, sem plano), no HEAD de código revisado, iniciando o que cada linha precisa ter rodando. Isto NÃO é opcional; as execuções de quem construiu não substituem as suas.

1. Rode: `[comando de cada suíte da tabela Gate Check Commands do plan.md]`
2. Código de saída diferente de zero = pule o sensor (passo 5). Siga para a conferência de qualidade do código e relate a suíte vermelha como um Finding.
3. Registre os resultados:
   - Total de testes: [N]
   - Passaram: [N]
   - Falharam: [lista]
   - Pulados: [lista; cada um precisa de justificativa]

**Conferência de integridade dos testes:**

- Compare a contagem atual de testes com a de antes desta funcionalidade
- Se a contagem DIMINUIU: investigue por quê. Testes só devem ser apagados com justificativa explícita.
- Se asserções foram enfraquecidas (menos específicas que antes): aponte como possível regressão

Cruze a tabela com a documentação de testes, o CI e os scripts do projeto, inclusive scripts que o executor geral pula. Uma suíte existente que foi omitida é um Finding, mesmo quando os arquivos dela não mudaram. Uma suíte que você não conseguiu rodar é relatada como não verificada, nunca inventada.

### 5. Sensor de discriminação (OBRIGATÓRIO: sempre roda depois que o gate passa)

O sensor dá a garantia empírica de que os testes conseguem mesmo detectar regressões. Ele roda em uma área isolada e descartável; a árvore de trabalho real nunca é modificada.

**Como funciona:**

1. **Prepare uma área isolada.** Nunca faça mutações na árvore real. Escolha uma:
   - Preferida: um git worktree temporário (`git worktree add <scratch-path> HEAD`); faça a mutação e rode os testes ali; depois, `git worktree remove --force <scratch-path>`.
   - Alternativa (sem git ou sem worktree): copie só os arquivos afetados para um diretório temporário, faça a mutação nas cópias, aponte o executor de testes para elas (ou restaure os originais a partir das cópias de segurança) e, depois, apague o diretório temporário.
   - **Proibido:** `git stash` / `git stash pop`. Um stash registra o estado *antes* da mutação; o pop não desfaz uma mutação aplicada depois e, em uma árvore limpa, `git stash` não cria entrada nenhuma. A falha ficaria na árvore real.
2. **Capture uma referência inicial.** Registre o `git status --porcelain` (ou equivalente) da árvore real *antes* de qualquer trabalho do sensor. Ele precisa estar igual depois da limpeza.
3. **Injete uma falha de comportamento** na cópia isolada do código novo que esta funcionalidade introduziu. Escolha uma mutação proporcional ao risco do código:
   - Inverter uma condição booleana (`if (x)` → `if (!x)`, `>` → `>=`)
   - Mudar um valor de retorno (código de status errado, campo errado, zero no lugar de um valor calculado)
   - Erro de uma unidade, off-by-one (deslocar o limite de um laço, mudar o índice de um slice)
   - Remover um efeito colateral exigido (apagar uma chamada de método que o plano exige)
4. **Rode os testes** que cobrem o código com a mutação, na área isolada. Use o comando daquela suíte na tabela Gate Check Commands.
5. **Confirme que o mutante morreu** (os testes FALHAM). Descarte a área isolada (remova o worktree ou apague as cópias). Um erro de importação ou de ambiente, ou uma falha que nenhum teste exercitou, não conta como morte.
6. **Verifique o isolamento.** Rode de novo `git status --porcelain` na árvore real e confirme que é igual à referência do passo 2. Se for diferente, PARE: restaure a árvore real antes de continuar e trate a execução do sensor como inválida.
7. **Se um mutante sobreviver** (os testes ainda passam depois da falha), os testes não distinguem aquele comportamento: acrescente um achado para fortalecer a asserção.

**Níveis (proporcionais, não opcionais):**

| Contexto | Profundidade do sensor |
| --- | --- |
| Padrão (todas as funcionalidades) | Injeção leve de falhas: 1 a 3 mutações de comportamento por funcionalidade, focadas no código novo de maior risco |
| P0 / caminhos críticos (pagamento, auth, integridade de dados) | Execução completa de mutação: use a ferramenta de mutação adequada à linguagem, se houver (por exemplo, Stryker, mutmut, cargo-mutants, pitest); senão, aumente as mutações manuais para ≥5, cobrindo todas as ramificações |

**Independente de stack:** o sensor mira o comportamento (o que o código faz), não uma ferramenta específica. Qualquer linguagem, qualquer framework.

**Relato:** registre cada tentativa de mutação em `## Discrimination Sensor`, com as colunas do template abaixo. Em `Killed?`, comece com `yes` se os testes detectaram a falha ou com `no` se o mutante sobreviveu; o gate lê essa palavra em inglês. Mutantes sobreviventes viram achados antes de a funcionalidade ser marcada como pronta. Se o sensor não puder ser exercitado, relate o bloqueio antes de um PASS.

Para um sobrevivente que o usuário recusa explicitamente, copie a célula `Fault` completa dele, sem mudanças, para a célula `Finding` daquele item e registre em `Closed` a recusa citada daquele item. O rótulo não pode ser vazio e precisa aparecer exatamente uma vez entre as linhas `Fault` do sensor e exatamente uma vez em Findings; só o espaço em volta do texto da célula é ignorado. Mantenha `Killed?` com o `no` real: a recusa resolve só aquele achado, nunca o sensor inteiro.

### 6. Conferência de qualidade do código (OBRIGATÓRIA)

Para cada arquivo mudado, confira contra os [princípios de código](../../spec-plan/references/coding-principles.md) comuns:

| Conferência | Passa? |
| --- | --- |
| Nenhuma funcionalidade além do que foi pedido | |
| Nenhuma abstração para código de uso único | |
| Nenhuma "flexibilidade" desnecessária acrescentada | |
| Só tocou nos arquivos que o plano exige | |
| Não "melhorou" código sem relação | |
| Segue os padrões e o estilo existentes | |
| Um engenheiro sênior aprovaria? | |
| Os testes correspondem a critérios de aceitação e não são rasos (confira uma história por amostragem) | |
| Resultado ancorado no plano: o valor afirmado por cada teste corresponde ao resultado definido no plano (ou a lacuna foi apontada) | |
| Expectativa de cobertura por camada atendida: na lógica de domínio, as asserções dos testes correspondem 1:1 aos critérios; rotas e e2e cobrem o caminho feliz, os casos extremos e os erros de cada rota no escopo | |
| Cada teste no escopo corresponde a um critério do plano, a um caso extremo listado ou a um check (nenhum teste sem dono) | |
| Diretrizes documentadas de qualidade e testes do projeto seguidas (cite o arquivo, ou "none - strong defaults applied") | |

❌ Algum "Não"? → É um achado; corrija antes de marcar como concluído.

### 6b. Fotos das telas (só para funcionalidade com tela)

Pule este passo em trabalho só de backend ou infraestrutura. Quem o roda é o Verificador, não o autor, e só depois que o gate e o sensor (passos 4 e 5) terminam, nunca ao mesmo tempo: os dois usam o app rodando.

1. Inicie o app localmente, já logado com a conta de teste do próprio projeto (dos arquivos de exemplo ou de seed). Se não houver, pergunte ao usuário uma vez e registre no projeto.
2. Tire uma foto de cada tela que esta funcionalidade mudou, com 375, 768 e 1280 px de largura. Salve como `captures/review-<screen>-<width>.png`.
   - Depois, chegue a cada linha da tabela `## Screen states` do plano, com a conta, os dados e a largura que a linha cita, e fotografe ou teste; salve a foto como `captures/review-<screen>-row<N>.png`, em que N é o número da linha na tabela. Com mais de uma tela, uma linha alcançada por um teste é escrita com a tela dela: `<screen> row <N>` na linha que cita o teste.
   - As outras contas vêm dos arquivos de seed do projeto. Uma linha sobre uma conta é alcançada entrando com aquela conta, em uma sessão de navegador própria, com os dados que a linha cita realmente no banco: uma resposta simulada não consegue mostrar o que uma conta tem permissão de ver.
   - Um estado que os dados não têm é montado em uma cópia descartável do banco; uma resposta simulada no navegador só substitui uma falha ou uma resposta lenta. Diga no relatório qual você usou.
   - Uma linha que você não conseguiu alcançar é escrita como `<screen> row <N> - not reached - <motivo>` (o gate procura `not reached`), nunca como aprovada, e o veredito não é PASS enquanto houver uma aberta: diga ao usuário quais linhas e por quê.
3. Quando um critério cita uma captura (uma imagem modelo), chegue também àquele estado e tire a foto dele em uma janela de navegador no tamanho da captura (o tamanho em pixels dividido pela escala), para que a página se organize como na captura; uma imagem redimensionada depois não faz isso. A imagem de quem construiu é a alegação de quem construiu: salve a sua como `captures/<capture>.running.png` por cima dela e julgue a sua própria imagem como diz [Inventário da tela](#inventário-da-tela).
4. Olhe cada foto antes de mostrá-la e anote cada defeito que vir. Quando o projeto tem um manual de design (o arquivo que `AGENTS.md` ou `CLAUDE.md` indica para telas, ou um `DESIGN.md`), meça também cada tela mudada no app rodando, a 375 e 1280 px: a distância entre linhas consecutivas de cada card, a altura de cada linha, o tamanho e o peso de cada texto e o tamanho de cada controle. Compare cada medida com o critério daquela tela no plano, que cita a regra do manual para aquela peça ou declara o valor que o usuário aprovou para aquela tela.
   - Primeiro, confira que cada elemento usa a peça que a linha `**Pieces:**` do plano cita. Um elemento feito à mão onde a linha cita uma peça é um defeito, escrito com o elemento, a peça e a linha do manual. Também é defeito a peça certa com uma variante que o manual dá para outro lugar (como o tamanho para dentro de um card, de uma lista ou de uma tabela usado na página) ou com a aparência sobrescrita na tela.
   - Uma medida que difere da regra em um elemento que usa a peça dele, com a variante que o manual indica para aquele lugar, é uma nota na coluna `Defects`, com os dois valores e a seção do manual, e não um defeito.
   - Uma medida que difere em uma parte da tela que esta funcionalidade não acrescentou nem mudou (o diff dela não a toca) já estava lá: escreva-a na coluna `Defects` como `already there`, com os dois valores; ela não é defeito nem linha de `## Findings`.
5. Cada defeito vai para o plano de correção (passo 8) e torna o veredito FAIL, como um problema do UAT interativo.
6. Mostre as fotos ao usuário com o resultado da revisão, todas as vezes, mesmo quando o passo 7 não roda.

Se o app não abrir, o resultado é "Não deu para revisar as telas", com o motivo, e o PR não é marcado como pronto até o usuário decidir.

#### Inventário da tela

Julgue aquele único estado. Um fato que vive em outro estado não é uma lacuna nesta imagem. Um clique que não está na imagem não é uma lacuna quando o estado resultante está.

Abra a captura e a imagem dela juntas. Primeiro, escreva o inventário da captura: uma linha por coisa que ela desenha, ou seja, cada região, controle, rótulo e frase, chip, marca de estado, linha, item de legenda e o arranjo de cada região. Depois, marque cada linha `same` ou `differs`, aplicando o que `## Differences from the source` lista, e, para `differs`, diga o que a imagem desenha no lugar. A correção cobre o que as linhas citam e nada mais, então o inventário é o julgamento inteiro: algo que nenhuma linha cita nunca é conferido.

O que conta como `differs`:

- **controls**: falta um controle que a captura mostra, ou há um que ela não mostra
- **arrangement**: não são as mesmas regiões nos mesmos lugares, com o mesmo aninhamento
- **copy**: texto visível que a captura fixa está errado; uma data que acompanha o dia em que a imagem foi tirada não está errada
- **drawing**: um elemento desenhado de outro jeito: uma linha, uma borda, um badge, a forma de uma barra, o layout de um medidor ou de um formulário
- **render**: sobreposto, cortado, fora da janela pela rolagem, ilegível, ou um componente que o resto do app não usa

Espaçamento exato e tom de cor são uma nota em uma linha `same`. Peso e tamanho da fonte são desenho: negrito onde a captura é regular, ou o contrário, ou um tamanho um degrau diferente, é `differs`. Uma imagem com uma linha `differs` está `diverges`; caso contrário, está `matches`. Cada linha `differs` é um defeito (item 5).

Escreva `.specs/features/<feature>/screens.md`: a tabela de vereditos e, depois, um inventário por imagem.

```markdown
# <Feature> screens

**Verifier**: independent sub-agent (author != verifier)

| Screen | Compared with | Verdict | Finding |
| --- | --- | --- | --- |
| `captures/billing--card-form.running.png` | `captures/billing--card-form.png` | diverges | 2 rows differ |

### `captures/billing--card-form.running.png`

| Element | Result | Picture draws |
| --- | --- | --- |
| header: title `Billing`, close `×` on the right | same | |
| card form: number, expiry and CVC on one row | differs | expiry and CVC on a second row |
```

### 7. UAT interativo (se a funcionalidade é voltada ao usuário)

Para cada entrega testável, apresente um teste por vez, com as fotos dele do passo 6b:

```
Teste [N]: [Nome do teste]

Esperado: [o que deve acontecer, específico e observável]

→ Isto funciona? Descreva o que você vê.
```

Espere a resposta do usuário:

| O usuário diz | Interprete como |
| --- | --- |
| "sim", "passou", "funciona", "próximo", "yes", "pass", "works", "next" | ✅ Pass |
| "pula", "não dá para testar", "skip", "can't test", "n/a" | ⏭️ Skip |
| Qualquer outra coisa | ❌ Issue: registre literalmente |

**Inferência de severidade (nunca pergunte a severidade ao usuário):**

| A descrição do usuário contém | Severidade inferida |
| --- | --- |
| trava, erro, exceção, falha, quebrado (crash, error, exception, fails, broken) | Blocker |
| não funciona, errado, falta, não consigo (doesn't work, wrong, missing, can't) | Major |
| lento, estranho, esquisito, menor, pequeno (slow, weird, off, minor, small) | Minor |
| cor, fonte, espaçamento, alinhamento, visual (color, font, spacing, alignment, visual) | Cosmetic |
| (não está claro) | Major (padrão) |

### 8. Gere planos de correção (se houver problemas)

Para cada problema encontrado no UAT, nas fotos (passo 6b), pelo Verificador ou nos relatórios Standards e Spec:

1. **Diagnostique:** analise o código para encontrar a causa raiz
2. **Crie o item de correção:** escreva uma linha em `## Findings` com:
   - What: a correção específica
   - Where: os caminhos dos arquivos
   - Verify: como provar que a correção funciona
   - Done when: os critérios de aceitação da correção
   - Breaks (a célula `Breaks`): o que a correção quebra ou deixa em aberto, procurado no código: os testes que afirmam o comportamento de hoje, os critérios do plano sobre o mesmo comportamento, os chamadores e as tabelas ou componentes irmãos. Cada um com `file:line`, ou `nothing found - <o que foi procurado>`
   - Choices: cada escolha de que a correção precisa, que é do usuário e que o plano não resolve (duas leituras, um caso sem regra, fontes em conflito), cada uma com uma recomendação
   - Evidence (a célula `Evidence`), conforme a regra 12 do [core.md](../../spec-plan/references/core.md):
     - Passos: a partir de onde um usuário começa (rota, conta, dados). Um defeito de tela é mostrado na página a que um usuário chega, não em um componente renderizado sozinho.
     - Fonte, com a linha dela: o critério do plano com as emendas (ele vence uma captura em textos e rótulos), a captura aprovada (layout e cor), uma seção do DESIGN.md, o glossário, AGENTS.md/PROCESS.md, uma regra de permissão (dados visíveis a alguém sem permissão são um defeito) ou uma regra universal (texto cortado ou sobreposto, conteúdo fora da tela, dados perdidos, texto em inglês, tela quebrada).
     - Prova, feita por você: uma foto (o caminho dela em `captures/`), uma falha do sensor (o rótulo dela em `## Discrimination Sensor`), código citado (`file:line` no HEAD revisado) ou um teste ou probe descartável (colado em `## Finding proofs`, com o número do achado como título e as linhas da saída que falha). Quando o achado diz que duas coisas diferem, prove cada lado.
     - Um item que você não consegue provar: descarte-o ou escreva-o como pergunta, com a sua recomendação. Uma pergunta respondida que não muda nada é fechada como `Refused - user: "<palavras do usuário>"`.
3. **Apresente o plano de correção:** mostre todos os itens ao usuário para aprovação

Os itens de correção são executados pelo executor escolhido (`/implementar`, ou a sessão do Codex de `/gpt-implementar`), que preenche `Closed`.

**Limite:** no máximo 3 iterações de diagnóstico por problema. Se a causa raiz não aparecer depois de 3 tentativas, sinalize para investigação humana. O mesmo limite de 3 iterações vale para o ciclo de correção e nova verificação do Verificador: se as lacunas persistirem depois de 3 rodadas, leve ao usuário em vez de continuar o ciclo.

### 9. Escreva o relatório de verificação e devolva o resumo no chat (OBRIGATÓRIO)

Depois que todas as conferências terminarem, o Verificador PRECISA:

1. **Escrever o relatório persistido** em `.specs/features/[feature]/verification.md` (veja o template abaixo). Este arquivo é o artefato de evidência: sobrevive à sessão e pode ser consultado pelo CI, por revisores ou por agentes futuros. **Cada ❌ GAP, ⚠️ spec-precision gap, "Não" da qualidade do código, caso extremo não tratado, mutante sobrevivente, defeito de foto e problema do UAT também é uma linha de `## Findings`**, porque o gate lê essa tabela.
2. **Devolver um resumo curto no chat** ao orquestrador (veja a seção Resumo curto no chat abaixo). O orquestrador o mostra ao usuário e leva as lacunas, em ordem de gravidade, para itens de correção.

**Garantia determinística (rode, não confira a olho).** O gate é `python3 <build-review>/scripts/validate_verification.py <feature>` (veja O gate abaixo). Uma saída diferente de zero significa que a funcionalidade NÃO está pronta: conserte o relatório ou leve as lacunas do FAIL para itens de correção e rode de novo. Se não houver ferramenta de execução de código, confirme o mesmo lendo o `verification.md`.

### 10. Extraia lições (OBRIGATÓRIO quando o verification.md tem sinal)

Esta é a ação que encerra a validação, não uma fase separada. Logo depois de escrever o relatório, transforme as falhas comprovadas dele em orientação reaproveitável e local do projeto, seguindo [memory.md](../../spec-plan/references/memory.md): para cada mutante sobrevivente, spec-precision gap, critério que falhou ou ficou sem cobertura, ou outro achado, registre uma lição geral e curta com `python3 <spec-plan>/scripts/lessons.py add` (o script exige a comprovação e cuida de todo o registro). Um PASS limpo, sem sinal → não registre nada. Se houve sinal, mas nenhuma lição foi registrada, diga isso no chat.

---

## Resumo curto no chat (devolvido depois da validação)

O Verificador devolve este bloco ao orquestrador depois de concluir todas as conferências:

```markdown
## Validation: [Feature] - [PASS ✅ | FAIL ❌]

**Plan-anchored check**: [N/N criteria matched plan outcome | M spec-precision gaps flagged]
**Gate**: [X passed, Y failed]
**Sensor**: [N mutations injected, N killed, N survived]
**Photos**: [N photos, N defects | no screen]
**Report**: `.specs/features/[feature]/verification.md`

**Ranked gaps** (if FAIL):
1. [Descrição da lacuna] - [critério ou check] - [file:line ou "no evidence"]
2. ...
```

---

## Template do relatório de verificação (`.specs/features/[feature]/verification.md`)

Os títulos, os cabeçalhos de tabela, os rótulos em negrito e os valores fixos ficam em inglês, porque o gate os lê. As linhas de exemplo também ficam como no original, para mostrar o formato.

```markdown
# [Feature] verification

**Verdict**: [PASS | FAIL]
**HEAD**: [sha do código revisado; unknown só sem git]
**Fixes**: [0 na inicial, depois 1 a 3]
**Proofs**: `proofs.md` at [sha]
**Date**: [YYYY-MM-DD]
**Plan**: `.specs/features/[feature]/plan.md`
**Diff range**: [intervalo de commits ou branch..HEAD]
**Verifier**: independent sub-agent (author ≠ verifier)

---

## Checks

| Check | Done | Test | Holds |
| ----- | ---- | ---- | ----- |
| C1    | ✅   | `stock-map.service.test.ts` `counts a Transfer in on its destination` | no - asserts the count, not the sign |
| C2    | ✅   | `transfers.e2e.test.ts` `rejects a transfer to the same location` | yes |

---

## Plan-Anchored Acceptance Criteria

| Criterion (WHEN X THEN Y) | Plan-defined outcome | `file:line` + assertion | Result |
| ------------------------- | -------------------- | ----------------------- | ------ |
| WHEN X THEN Y             | [valor ou estado preciso do plano] | `path/to/test.ts:42` - `expect(result.field).toBe(expected)` | ✅ PASS |
| WHEN C THEN D             | not precisely defined in plan | - | ⚠️ Spec-precision gap |

**Status**: ✅ All criteria covered / ❌ Gaps present / ⚠️ Spec-precision gaps flagged

---

## Discrimination Sensor

| Fault | File:line | Verification | Killed? |
| ----- | --------- | ------------ | ------- |
| Flipped condition `x > 0` → `x >= 0` | `src/service.ts:42` | `npx vitest run src/service` | yes - 2 tests failed |
| Removed side-effect call to `notify()` | `src/handler.ts:15` | `npx vitest run src/handler` | no - survived → finding |

**Sensor depth**: [lightweight / P0-full]
**Isolation**: porcelain before = after
**Result**: [N/N killed] - [PASS ✅ | FAIL ❌]

---

## Screen Photos (if the feature has a screen)

| Photo | Width / compared with | Defects |
| ----- | --------------------- | ------- |
| `captures/review-billing-375.png` | 375 | none |
| `captures/billing--card-form.running.png` | `captures/billing--card-form.png` | expiry and CVC on a second row |

---

## Interactive UAT Results (if performed)

| #   | Test        | Result   | Details                                         |
| --- | ----------- | -------- | ----------------------------------------------- |
| 1   | [Nome do teste] | ✅ Pass  | -                                           |
| 2   | [Nome do teste] | ❌ Issue | [Resposta literal do usuário] - Severity: [inferida] |
| 3   | [Nome do teste] | ⏭️ Skip  | [Motivo]                                    |

---

## Code Quality

| Principle        | Status |
| ---------------- | ------ |
| Minimum code     | ✅     |
| Surgical changes | ✅     |
| No scope creep   | ✅     |
| Matches patterns | ✅     |
| Plan-anchored outcome check (asserted values match plan) | ✅ |
| Per-layer Coverage Expectation met (domain 1:1 criteria; routes happy+edge+error) | ✅ |
| Every test maps to a plan requirement - no unclaimed tests | ✅ |
| Documented guidelines followed: [arquivos ou "none - strong defaults applied"] | ✅ |

---

## Edge Cases

- [x] Edge case 1: Handled correctly
- [ ] Edge case 2: NOT handled - needs fix

**Own examples**: [valor testado] - [resultado]; [valor testado] - [resultado]

---

## Test integrity

- **Gate commands**: [cada suíte da tabela Gate Check Commands]
- **Result**: [X] passed, [Y] failed, [Z] skipped
- **Test count before feature**: [N]
- **Test count after feature**: [M]
- **Delta**: [+(M - N) new tests]
- **Skipped tests**: [lista, com a justificativa de cada um]
- **Failures**: [lista, com detalhes]

---

## Findings

| Finding | Evidence | Fix | Closed | Breaks |
| ------- | -------- | --- | ------ | ------ |
| Removed side-effect call to `notify()` | sensor fault "Removed side-effect call to notify()" survived (see ## Discrimination Sensor) - source: criterion 4 requires the notification | What / Where / Verify / Done when - source: Verifier - severity: Major | | `orders.test.ts:41` asserts no notification on a draft order |
| Expiry and CVC on a second row | `/billing`, account with a saved card, 390 px - source: criterion 7 binds `captures/billing--card-form.png` - proof: `captures/billing--card-form.running.png` | ... - source: photos - severity: Cosmetic | | nothing found - searched the tests and callers of `CardForm` |

## Finding proofs

### 3
~~~ts
// throwaway test, scratch worktree at the reviewed HEAD
expect(portionLabel({ grams: 1500 })).toBe('1500 g')
~~~
~~~
FAIL  portion.test.ts > 1500 g  Expected: "1500 g"  Received: "1,5 g"
~~~

---

## Summary

**Overall**: ✅ Ready | ⚠️ Issues | ❌ Not Ready

**Plan-anchored check**: [N/N criteria matched plan outcome | M spec-precision gaps]
**Sensor**: [N/N mutations killed]
**Gate**: [X passed]

**What works**: [Lista]

**Issues found**: [Problema 1: como corrigir]

**Next steps**: [Ação]
```

Cada check ganha uma linha em `## Checks` com o teste citado; o gate recusa uma linha que falta ou um `Test` vazio. Sem nada a relatar, escreva `None - <uma linha sobre o que foi sondado>` em `## Findings` e `**Verdict**: PASS`.

O executor preenche `Closed` com o commit que corrige cada achado e o check que agora o prova. Um item que o usuário recusa explicitamente usa, em vez disso, `Refused - user: "<palavras reais>"` em `Closed`; nunca invente essa resposta nem apresente uma recusa como correção. O gate recusa um `Closed` vazio ou uma recusa sem palavras citadas. Uma correção de código ainda exige uma revisão nova: não atualize o HEAD revisado em nome do Verificador. Mantenha `**Fixes**` cumulativo (0 na inicial, depois 1 a 3), os achados anteriores e os commits que os fecharam.

## O gate

```bash
python3 <build-review>/scripts/validate_verification.py <feature>
```

Ele lê:

- o `proofs.md` no `HEAD` (cada check e cada execução tem uma linha aprovada);
- a tabela `## Checks` (uma linha com um teste para cada check);
- a linha `**Approved**:` real do plan.md (ou do checks.md, sem plano);
- todos os achados fechados;
- a tabela do sensor (nenhum sobrevivente não recusado ao lado de um PASS);
- o `**Verdict**`, o `**HEAD**` do código revisado e o `**Fixes**` (0 a 3) do verification.md.

Uma mudança de código depois daquela revisão falha; um commit só de evidência em `.specs/` não falha, e uma mudança só em arquivos de teste passa com um aviso que os lista. Sem git, a atualidade é explicitamente degradada e avisada, como no SKILL.md da `build-review`. `0` significa que a funcionalidade está pronta. O gate não lê as fotos, o UAT nem os relatórios Standards e Spec: os problemas deles só contam como linhas de `## Findings`.

---

## Dicas

- **A validação nunca é oferecida:** ela sempre roda depois do último commit; não pergunte ao usuário se deve rodá-la
- **Ancorada no plano, não só coberta:** "existe uma asserção" não basta; a asserção precisa mirar o resultado definido no plano
- **Sensor só na área isolada:** nunca faça mutações na árvore real; use um worktree temporário ou cópias de arquivos (nunca `git stash`), rode, descarte e confirme que o porcelain é igual à referência de antes do sensor
- **Mutantes sobreviventes são achados:** não marque a funcionalidade como pronta se o sensor encontrou testes fracos
- **S1 primeiro:** o MVP precisa funcionar antes do resto
- **WHEN/THEN = teste:** cada critério é um caso de teste
- **Seja específico:** "não funciona" não ajuda
- **Recomende correções:** não relate só os problemas, escreva os itens de correção
- **A conferência de qualidade é obrigatória:** não é opcional
- **Infira a severidade:** nunca pergunte ao usuário "quão grave é isto?"
- **No máximo 3 iterações de diagnóstico:** evita ciclos infinitos de investigação
- **Sempre escreva o arquivo do relatório:** `.specs/features/[feature]/verification.md` é o artefato de evidência persistido
- **Extraia lições depois de escrever:** transforme falhas comprovadas em lições com `scripts/lessons.py` ([memory.md](../../spec-plan/references/memory.md)); PASS limpo → nenhuma lição
