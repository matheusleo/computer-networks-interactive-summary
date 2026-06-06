# Revisão — Capítulo 4 (cap4.html): A Subcamada de Controle de Acesso ao Meio

**Arquivo-alvo:** `chapters/cap4.html` · **Branch:** `review/summary`
**Restrições globais (não negociáveis):**
- **Aditivo apenas.** Nenhuma remoção ou refatoração de prosa/markup existente. Melhorias de widget *podem* alterar o JS do próprio widget (dentro do `<script>` inline), mas não podem quebrar o comportamento atual.
- **Limite de exercícios:** `data-quiz` + `data-reveal` ≤ 12. **Hoje há 10** (6 `data-quiz`, 4 `data-reveal`) → **orçamento de +2**. Workstream B pode adicionar no máximo 2.
- **Tier intermediário preservado:** 4.5 (WiMAX), 4.6 (Bluetooth), 4.7 (RFID) — sem widgets nem exercícios dedicados. Não criar nada para essas seções.
- **Toda prosa em pt-BR.** Usar apenas o design system existente (classes de `assets/styles.css`, variáveis CSS `var(--...)`).
- **Verificação:** ao final de cada workstream, `python3 scripts/verify_chapter.py chapters/cap4.html` deve imprimir `OK — all checks passed`.

## Avaliação geral

A prosa do capítulo já está sólida e cobre fielmente o livro (verificado contra PDF pp. 286–300 de §4.2 e pp. 357–373 de §4.8). As expansões abaixo preenchem detalhes concretos do livro que ficaram de fora, sem reescrever nada. Os widgets existentes (ALOHA, CSMA/CD, terminal escondido, quadro Ethernet) funcionam; há uma melhoria de alto valor (curvas CSMA no gráfico) e duas lacunas óbvias de widget na §4.8 (bridges com aprendizagem; etiqueta VLAN), que hoje não tem nenhum widget apesar de ser uma das seções mais ricas.

---

## Separação de território (paralelismo sem conflito)

As duas workstreams editam o **mesmo arquivo** mas **regiões disjuntas**:

- **Workstream A — Conteúdo:** insere `<p>` novos **dentro de `<section class="content-section">`**, sempre *imediatamente antes* do `<div class="widget">` da seção (ou, se a seção não tem widget, antes do `<p class="source-ref">`). Nunca toca em widgets, no `<script>` final, nem na `<section class="exercises">`.
- **Workstream B — Widgets & Exercícios:** edita (1) o markup dos `<div class="widget">`, (2) o `<script>` inline (linhas ~289–500), e (3) faz **append** de exercícios ao final da `<section class="exercises">` (depois do exercício 10, antes de `</section>` na linha ~271). Nunca toca na prosa das `content-section`.

Como A só insere antes de widgets/source-ref e B só toca widgets + bloco de exercícios + script, não há sobreposição de linhas. Cada item abaixo traz uma **âncora literal única** (string que ocorre uma única vez no arquivo) para o `Edit`.

---

# Workstream A — Conteúdo (expansões de prosa)

> Território: prosa dentro das `content-section`. Cada item insere um ou mais `<p>` **antes** da âncora indicada. Âncoras são literais únicos já presentes no arquivo.

### A1 — [média] Desempenho dos protocolos sem colisão (4.2.3)
- **Âncora (inserir antes desta linha):** `      <div class="widget" data-csmacd>`
- **O que fazer:** Adicionar 1 parágrafo sobre o desempenho do bit-map e do token (livro pp. 271–272), hoje ausente: a espera média de uma estação de número baixo é ~1,5N slots e de número alto ~0,5N (média N slots); a eficiência do bit-map é `d/(d+N)` em carga baixa e `d/(d+1)` em carga alta; mencionar que Token Ring (802.5), FDDI e RPR (802.17) foram batidos pela Ethernet comutada. Manter pt-BR e o estilo de prosa do restante.
- **Critério de aceitação:** novo `<p>` aparece logo antes do widget CSMA/CD; cita N/2, 1,5N ou eficiência `d/(d+N)`; nenhum texto pré-existente alterado; `verify_chapter.py` continua OK.

### A2 — [baixa] Eficiência do countdown binário (4.2.3)
- **Âncora:** mesma seção 4.2.3; inserir como continuação do item A1 (mesmo `Edit`, parágrafo adicional) **ou** anexar uma frase ao bloco A1.
- **O que fazer:** Tornar explícita a fórmula de eficiência do countdown binário `d/(d + log₂N)` e a observação do livro de que, se o endereço do emissor for o primeiro campo do quadro, nem esses `log₂N` bits são desperdiçados (eficiência 100%). Hoje a prosa diz "eficiência de 100%" sem a fórmula intermediária.
- **Critério de aceitação:** texto menciona `d/(d + log₂N)`; integrado sem conflito com A1.

### A3 — [média] Visão de pilha de protocolos e cut-through nas bridges (4.8.2)
- **Âncora (inserir antes desta linha):** `      <h3>4.8.3 Bridges com árvore de cobertura (spanning tree)</h3>`
- **O que fazer:** Adicionar 1 parágrafo cobrindo dois pontos do livro (pp. 336–337) que faltam: (a) que a bridge é implementada em VLSI fazendo lookup/atualização em microssegundos e que o cut-through também é chamado de *wormhole routing*; (b) a visão de pilha (Fig. 4-42): o quadro sobe da física para a MAC estendida, passa por uma função de *relay* dentro da própria camada MAC e desce de novo — a bridge **nunca** olha o pacote IP interno, preservando o isolamento de camadas. A prosa atual já menciona cut-through, então o novo parágrafo deve **complementar** (relay/wormhole/VLSI), não repetir.
- **Critério de aceitação:** novo `<p>` antes do `<h3>` de 4.8.3; cita "relay" e "wormhole" (ou VLSI/microssegundos); a frase existente sobre cut-through em 4.8.2 permanece intacta.

### A4 — [baixa] Buffering e disparidade de velocidades entre portas (4.8.4)
- **Âncora (inserir antes desta linha):** `      <h3>4.8.5 VLANs (Redes Locais Virtuais)</h3>`
- **O que fazer:** Adicionar 1 parágrafo sobre um detalhe concreto do livro (p. 341) ausente: como cada porta da bridge pode rodar a velocidades diferentes (10/100/1000 Mbps), a bridge precisa de **buffer**; se uma porta Gigabit despeja bits numa porta de 10 Mbps mais rápido do que esta retransmite, o buffer pode esgotar e a bridge passa a **descartar quadros**. Reforça por que bridges modernas servem um único tipo de rede e por que roteadores (não bridges) interligam tipos diferentes de LAN.
- **Critério de aceitação:** novo `<p>` antes do `<h3>` de 4.8.5; menciona buffer + descarte por disparidade de velocidade; nada removido.

---

# Workstream B — Widgets & Exercícios

> Território: markup dos widgets, `<script>` inline (~289–500) e append na `<section class="exercises">`. Não tocar na prosa das `content-section`.

## Melhorias de widget existente

### B1 — [alta] Adicionar curvas CSMA ao gráfico de vazão ALOHA
- **Conceito ensinado:** por que o CSMA supera o teto de 1/e do ALOHA slotted (Fig. 4-4 do livro, pp. 268).
- **Âncoras:**
  - Markup: linha `      <div class="widget" data-aloha>` (adicionar um par de checkboxes/legenda para alternar as curvas CSMA) e a linha de resultado `      <p>ALOHA puro: <span class="result pure-out">0.135</span>` (estender com os valores CSMA, sem remover os existentes).
  - JS: bloco `// ---- Widget: vazão do ALOHA (puro vs slotted) ----` (linha ~290), função `curve(...)` e `draw(g)`.
- **O que fazer:** Adicionar 2 curvas extras no canvas — CSMA não-persistente `S = G(1+G... )` (usar a aproximação didática `S = G·e⁻ᵃᴳ`/forma do livro **ou**, mais simples e fiel ao gráfico, as curvas 1-persistente e não-persistente desenhadas a partir das fórmulas padrão de Tobagi/Kleinrock com `a→0`) e exibi-las com cor distinta + entrada na legenda. **Importante:** como `Smax=0.4` atualmente trunca curvas CSMA (que sobem perto de 1,0), trocar `Smax` para `1.0` e reescalar os rótulos do eixo Y (esses são valores internos do widget, não prosa — permitido). As curvas ALOHA continuam visíveis. Adicionar checkbox "mostrar curvas CSMA" para não poluir.
- **Critério de aceitação:** o widget desenha ≥1 curva CSMA acima de 0,4 quando ativada; as curvas ALOHA e o marcador do slider continuam corretos em `G`; a leitura puro/slotted no rodapé não regride. Verificação visual no navegador (ou declarar "UI não verificada em navegador").
- **Alternativa de menor risco (se a fórmula CSMA gerar incerteza):** em vez de novas curvas, adicionar uma linha horizontal tracejada em `S = 1/e ≈ 0,368` rotulada "teto do ALOHA slotted", deixando claro o limite que o CSMA rompe. Escolher esta se não houver como verificar a fórmula numericamente.

### B2 — [baixa] Anotar o instante de vazão máxima no gráfico ALOHA
- **Âncora JS:** função `draw(g)` no bloco `data-aloha`.
- **O que fazer:** Marcar com pequenos rótulos os picos `G=0,5 (S≈0,184)` e `G=1 (S≈0,368)` no canvas (texto fixo via `ctx.fillText`). Puramente aditivo no desenho.
- **Critério de aceitação:** os dois picos aparecem rotulados; nenhuma curva existente alterada.

## Novos widgets

### B3 — [alta] Simulador de bridge com aprendizagem retroativa (backward learning)
- **Conceito ensinado:** §4.8.2 — como a bridge preenche a tabela hash `origem→porta` e aplica as 3 regras (descartar / encaminhar / flooding). Hoje a §4.8 **não tem nenhum widget** apesar de ser uma seção central.
- **Markup (inserir antes desta âncora):** `      <h3>4.8.4 Repetidores, hubs, bridges, switches, roteadores e gateways</h3>` — colocar o `<div class="widget" data-bridge>` logo após a prosa de 4.8.2/4.8.3 (territorialmente em B porque é widget; a prosa de A3 fica acima do `<h3>` de 4.8.3, então não colide — B3 entra antes do `<h3>` de 4.8.4).
  - **Nota de coordenação com A:** A3 insere antes de `<h3>4.8.3`, A4 antes de `<h3>4.8.5`. B3 insere antes de `<h3>4.8.4`. Três âncoras distintas → sem conflito de `Edit`.
- **Markup contract:** `<div class="widget" data-bridge>` com `<h4>`, prosa curta, botões "estação X envia para Y" (3–4 estações em 2 portas), uma `<table>` que mostra a tabela hash crescendo (`endereço · porta · idade`) e uma linha de log dizendo a decisão tomada (descartou / encaminhou porta N / flooding). `<button class="reset-btn">Esvaziar tabela</button>`.
- **Inline script:** novo bloco IIFE `(function(){ const w = document.querySelector('[data-bridge]'); if(!w) return; ... })();` anexado dentro do `<script>` existente (antes de `</script>` na linha ~500). Lógica: estado = objeto `{addr: port}`; ao "enviar A→C": registra A na porta de origem; se destino conhecido e mesma porta → descarta; porta diferente → encaminha; desconhecido → flooding. Renderiza tabela + log.
- **Critério de aceitação:** clicar nos botões preenche a tabela e, após a primeira aparição de cada origem, o flooding cessa para destinos conhecidos; "Esvaziar tabela" zera o estado; usa apenas classes/variáveis do design system. `verify_chapter.py` reporta ≥2 widgets (já cumprido) e segue OK.

### B4 — [média] Diagrama da etiqueta 802.1Q (formato de quadro VLAN)
- **Conceito ensinado:** §4.8.5 — o par de campos de 2 bytes inserido pelo 802.1Q (VLAN protocol ID 0x8100, Priority 3 bits, CFI, VLAN identifier 12 bits) e que a 1ª bridge ciente adiciona a etiqueta e a última remove.
- **Markup (inserir antes desta âncora):** `      <p class="source-ref">Fonte: Tanenbaum &amp; Wetherall, 5ª ed., §4.8 (pp. 332–349).</p>` — colocar o `<div class="widget" data-vlan>` imediatamente antes desse source-ref (fim da §4.8). Reaproveitar o padrão clicável do widget Ethernet existente (campos clicáveis → painel de detalhe).
- **Markup contract:** `<div class="widget" data-vlan>` com `.vlan-frame` (flex de campos clicáveis: Destino, Origem, **Tag (0x8100) + Pri/CFI/VID**, Length, Dados, Pad, Checksum) e `.vlan-detail`. Reusar o estilo inline dos botões do widget Ethernet.
- **Inline script:** novo IIFE `(function(){ const w = document.querySelector('[data-vlan]'); ... })();` anexado ao `<script>`. Cada campo clicado mostra função + tamanho (espelhando o widget Ethernet). Destacar o campo Tag explicando o 0x8100 (>1500 → lido como tipo por placas legadas) e os 12 bits de VLAN ID.
- **Critério de aceitação:** clicar nos campos exibe descrições corretas; o limite 1518→1522 bytes é mencionado no detalhe da Tag; nenhuma alteração no widget Ethernet existente; verificação visual ou disclaimer.
- **Decisão de escopo:** B3 e B4 são independentes. Se houver pressão de tempo, **priorizar B3** (cobre conceito mais central e mais cobrado em prova) e tratar B4 como opcional.

## Novos exercícios (máx. +2 — orçamento total ≤ 12)

> Append ao final da `<section class="exercises">`, **depois** do `<div ... >` do exercício 10 (`data-reveal`, "alocação estática (FDM/TDM)") e **antes** de `    </section>` (linha ~271). Numerar 11 e 12.

### B5 — [média] Exercício 11 — protocolos sem colisão (data-quiz)
- **Âncora (inserir antes):** `    </section>` que fecha os exercícios (a primeira `</section>` após o bloco do exercício 10). Para unicidade, ancorar no fim do exercício 10: a linha `        <div class="answer">O tráfego de computadores é intermitente` é única; inserir o novo `<div class="quiz" data-quiz>` após o `</div>` de fechamento desse exercício.
- **Conceito:** por que o countdown binário atinge eficiência de 100% (vs bit-map `d/(d+N)`), ou por que protocolos sem colisão vencem em carga alta. Resposta correta + 3 distratores. Incluir `<div class="explanation">`.
- **Critério de aceitação:** 1 `data-quiz` com exatamente um `data-correct`; contagem total de exercícios = 11; `verify_chapter.py` OK (≤12).

### B6 — [média] Exercício 12 — aprendizagem retroativa / regras de encaminhamento (data-reveal)
- **Âncora:** logo após o exercício 11 inserido em B5.
- **Conceito:** enunciar as 3 regras da bridge (descartar se porta de destino = origem; encaminhar se diferentes; flooding se desconhecido) e por que o flooding cessa com o tempo (tabela aprendida + timestamps que expiram em poucos minutos). Formato `data-reveal` com `<button class="reveal-btn">Mostrar resposta</button>` e `<div class="answer">`.
- **Critério de aceitação:** 1 `data-reveal` válido; contagem total = 12 (no limite); `verify_chapter.py` OK. **Não adicionar um 13º exercício sob nenhuma hipótese.**

---

## Ordem sugerida e checagem final
1. Workstream A e B podem rodar **em paralelo** (territórios disjuntos confirmados acima).
2. Ao terminar, cada workstream roda `python3 scripts/verify_chapter.py chapters/cap4.html` (espera `OK`).
3. Abrir `chapters/cap4.html` no navegador e exercitar: gráfico ALOHA com curvas CSMA (B1), simulador de bridge (B3), widget VLAN (B4), e os exercícios 11–12. Se sem navegador, declarar "UI não verificada em navegador".
4. Confirmar contagem final: `grep -c 'data-quiz\|data-reveal' chapters/cap4.html` deve dar **12** (não mais).
