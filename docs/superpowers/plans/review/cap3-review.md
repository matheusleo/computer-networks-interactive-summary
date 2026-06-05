# Revisão do Capítulo 3 — A Camada de Enlace de Dados

> Plano de melhorias **aditivas** para `chapters/cap3.html`. Nada de remoção ou refatoração de conteúdo existente (melhorias de widget podem alterar o JS do próprio widget). Prosa em pt-BR. Sistema de design existente (`assets/styles.css` + variáveis CSS já definidas no `<style>` da página).

## Contexto e achados

Fonte: Tanenbaum & Wetherall, 5ª ed., Cap. 3 (livro pp. 193–256 = PDF 217–280). Verificação por amostragem do PDF: §3.2 (pp. 202–215) e §3.4 (pp. 234–244).

**Estado atual da página:**
- 5 seções de conteúdo (§3.1–§3.5) + conclusão + exercícios + bibliografia. Prosa densa e fiel ao livro.
- 3 widgets: Hamming(7,4) (§3.2), CRC passo a passo (§3.2), simulador janela deslizante GBN×SR (§3.4).
- **10 exercícios** (6 `data-quiz` + 4 `data-reveal`). Orçamento total ≤12 → **margem de 2** novos quizzes/reveals.

**Spot-check — onde a página está rasa em relação ao livro:**
1. **§3.4 — temporizadores múltiplos em software (Fig. 3-20):** o livro dedica ~1,5 página ao fato de o protocolo 5/6 precisar de um timer por quadro pendente, simulado por uma lista encadeada sobre um único relógio de hardware. A página **não menciona** isso. (livro pp. 238–239)
2. **§3.4 — ajuste do timeout e papel dos NAKs:** o livro discute o trade-off timer "tight" × "loose", o `ack_timer` auxiliar e como NAKs aceleram a recuperação antes do timeout. A página cita NAK e `ack_timer` de passagem, sem o trade-off de dimensionamento. (livro pp. 243–244)
3. **§3.4 — restrição MAX_SEQ no GBN:** a página afirma a regra mas não explica o cenário "os 8 quadros do segundo lote chegaram todos ou se perderam todos? o receptor mandaria ACK 7 em ambos os casos" que a motiva. (livro pp. 235–238)
4. **§3.2 — interleaving 2-D contra rajadas:** a prosa menciona em uma linha; o livro tem a Fig. 3-8 (matriz, paridade por coluna, transmissão por linha) — bom candidato a widget visual, conteúdo já presente.
5. **§3.5 / §3.1 — comparação de enquadramento** (byte count × byte stuffing × bit stuffing × violação de codificação) está dispersa na prosa; um widget tabular `data-tabs` consolidaria sem remover nada.

A prosa de §3.1, §3.2 (códigos), §3.3 e §3.5 está completa e fiel — **não há lacuna de prosa significativa fora de §3.4**. As melhorias de prosa concentram-se, portanto, em §3.4.

---

## Regras de paralelismo (sem conflito no mesmo arquivo)

Os dois workstreams editam **regiões disjuntas** de `chapters/cap3.html`:

- **Workstream A (Conteúdo):** insere `<p>`/`<h3>` de prosa **imediatamente antes da linha `<p class="source-ref">`** da seção correspondente. Cada item tem uma âncora literal única (a `source-ref` da seção) e insere conteúdo ANTES dela. Nunca toca em widgets, scripts, `<style>` ou exercícios.
- **Workstream B (Widgets & Exercícios):** toca apenas em (i) marcação de widget que vem **depois** da prosa e **antes** da `source-ref`, (ii) o bloco `<script>` no fim do `<body>`, (iii) o bloco `<style>` no `<head>`, (iv) a seção `<section class="exercises">`. Nunca edita parágrafos de prosa.

**Único ponto de atenção compartilhado:** ambos os workstreams inserem perto da mesma `source-ref` em §3.2 e §3.4. Convenção para evitar colisão: **Workstream A insere ANTES do primeiro widget existente da seção** (ou seja, logo após o último `<p>`/`<ul>` de prosa); **Workstream B insere widgets novos DEPOIS do último widget existente da seção** (logo antes da `source-ref`). Como A nunca escreve depois do primeiro widget e B nunca escreve antes do último widget, os intervalos não se sobrepõem.

---

## Workstream A — Conteúdo (somente prosa)

Território: parágrafos de prosa ANTES da `source-ref` de cada seção. Inserir após o último parágrafo de prosa existente e antes do primeiro `<div class="widget">` da seção (em §3.2 e §3.4) ou antes da `source-ref` (em seções sem widget).

### A1 — §3.4: Temporizadores múltiplos em software (alta)
- **Âncora (insere antes de):** o `<div class="widget">` cujo `<h4>` é `Simulador de janela deslizante: Go-Back-N vs Selective Repeat` (linha do `<div class="widget">` em §3.4). Inserir o novo `<h3>` + parágrafo imediatamente após o `<p>` que termina em "…esse timer deve ser bem mais curto que o timer de retransmissão de dados." (fim de 3.4.3).
- **O que fazer:** adicionar um `<h3>` (ex.: "Temporizadores em software e ajuste do timeout") com 1–2 parágrafos pt-BR cobrindo: (a) o protocolo com múltiplos quadros pendentes precisa logicamente de um timer por quadro, simulados por uma **lista encadeada** de timeouts sobre um único relógio de hardware (cada nó = ticks restantes + quadro + ponteiro), decrementando a cabeça a cada tick (Fig. 3-20 do livro); (b) o trade-off de dimensionar o timeout — "tight" quando o RTT é quase constante, "loose" (conservador) quando o desvio-padrão do atraso é grande — e como, no caso "loose", os **NAKs** aceleram a retransmissão sem esperar o timeout.
- **Critério de aceite:** novo `<h3>` presente em §3.4 antes do widget de janela deslizante; menciona explicitamente "lista encadeada"/"um único relógio" e o trade-off "tight × loose"; nenhum parágrafo existente alterado; `source-ref` de §3.4 intacta; verificador continua `OK`.

### A2 — §3.4: Por que MAX_SEQ (e não MAX_SEQ+1) no Go-Back-N (média)
- **Âncora (insere dentro do parágrafo de 3.4.2 OU como novo `<p>` após ele):** o parágrafo que começa com "Com pipelining surge a questão" e termina em "…uma rodada nova de quadros." (3.4.2). Inserir um novo `<p>` logo após esse parágrafo.
- **O que fazer:** novo `<p>` pt-BR explicando o cenário do livro (pp. 237–238): o emissor manda 0–7, recebe um ACK 7 piggybacked, manda outro lote 0–7; se todo o tráfego reverso se perde por um tempo, o receptor mandaria ACK 7 tanto se os 8 quadros do segundo lote chegaram quanto se todos se perderam — o emissor não tem como distinguir, por isso o número de quadros pendentes deve ser ≤ MAX_SEQ (8 valores → no máximo 7 pendentes).
- **Critério de aceite:** novo `<p>` em 3.4.2 que descreve o cenário "ACK 7 em ambos os casos"; não altera o parágrafo existente da regra; verificador `OK`.

### A3 — §3.4: Confirmação cumulativa e liberação de buffers (baixa)
- **Âncora:** parágrafo de 3.4.2 que termina em "…distinguir uma retransmissão completa de uma rodada nova de quadros." Inserir novo `<p>` após A2 (ou após o parágrafo se A2 não for feito).
- **O que fazer:** 1 parágrafo reforçando que, no GBN, ao chegar um ACK para o quadro *n*, o emissor pode liberar todos os buffers de *n*, *n*−1, … e reativar a camada de rede (`enable_network_layer`) se houver espaço na janela — conectando a confirmação cumulativa ao controle de fluxo (a página tem o exercício 8 sobre isso, mas a prosa não fecha o ponto de liberação de buffer/`network_layer_ready`).
- **Critério de aceite:** parágrafo presente; menciona liberação de buffers e reativação da camada de rede; nenhum conteúdo removido; verificador `OK`.

### A4 — §3.2: Nota sobre escolha de polinômio CRC e distância de Hamming (baixa)
- **Âncora:** o `<p>` de §3.2 que termina em "…quase toda LAN (Ethernet, 802.11) e enlaces ponto-a-ponto (packets over SONET) usam CRC." (último parágrafo de prosa de §3.2, imediatamente antes do widget Hamming). Inserir novo `<p>` após esse parágrafo.
- **O que fazer:** 1 parágrafo curto pt-BR fixando o ponto do livro (p. 215) que a página só menciona de passagem: o CRC-32 do IEEE 802 tem distância de Hamming **4** para tamanhos típicos, enquanto buscas exaustivas (Castagnoli 1993, Koopman 2002) acharam CRCs de mesmo grau com distância **6** — ser padrão não é o mesmo que ser ótimo; a popularidade do CRC vem do cálculo trivial em hardware (registradores de deslocamento, Peterson & Brown 1961).
- **Critério de aceite:** parágrafo presente antes do primeiro widget de §3.2; cita distância 4 vs 6 e hardware; `source-ref` de §3.2 intacta; verificador `OK`.

---

## Workstream B — Widgets & Exercícios

Território: `<style>` no `<head>`, marcação de widget (após o último widget existente de cada seção, antes da `source-ref`), `<script>` no fim do `<body>`, e `<section class="exercises">`. **Não** toca em parágrafos de prosa.

### Melhorias de widgets existentes

#### B1 — CRC: validar/exibir resto no destino e detecção de erro (alta)
- **Âncora:** widget com `<h4>Calculadora de CRC passo a passo` (marcação em §3.2) e o IIFE `// ---------- Widget: CRC passo a passo ----------` no `<script>`.
- **O que fazer:** após calcular o quadro transmitido T(x), adicionar um segundo passo no widget: um campo/checkbox "introduzir erro no bit *i*" (ou reusar o quadro como input) que **divide o quadro recebido por G(x) e mostra o resto** — resto 0 = sem erro detectado, resto ≠ 0 = erro detectado. Fecha o ciclo emissor→receptor que a prosa descreve mas o widget hoje só faz metade. Markup novo (label/input/output) inserido dentro do mesmo `<div class="widget">`, antes do `</div>`; lógica no mesmo IIFE.
- **Critério de aceite:** com o preset (dados `1101011111`, G `10011`) o widget mostra resto `0010` na transmissão e resto `0` na verificação do quadro íntegro; ao inverter um bit, mostra resto ≠ 0; nenhum comportamento existente quebrado.

#### B2 — Janela deslizante: mostrar ACKs cumulativos e contagem de retransmissões (média)
- **Âncora:** widget `<h4>Simulador de janela deslizante` (§3.4) e o IIFE `// ---------- Widget: janela deslizante (GBN vs SR) ----------`.
- **O que fazer:** acrescentar uma 4ª "lane" na timeline mostrando os **ACKs** que o receptor envia (cumulativo no GBN: ACK até k−1; individual/NAK no SR), e no painel de explicação exibir a **contagem de quadros retransmitidos** (N−k no GBN, 1 no SR) já calculada. Usar as classes `.frame.ack` e `.legend .l-ack` que **já existem** no `<style>` mas hoje não são usadas pela timeline. Apenas adição de DOM no `render()`.
- **Critério de aceite:** ao perder o quadro 2 (preset), o GBN mostra ACK 0,1 e retransmite 6 quadros; o SR mostra NAK 2 e retransmite 1; legenda "ACK" passa a corresponder a elementos visíveis; modos alternam sem erro de console.

#### B3 — Hamming: rótulo do bit corrigido e indicação "sem erro" mais clara (baixa)
- **Âncora:** widget `<h4>Demonstração interativa: código de Hamming(7,4)` e IIFE `// ---------- Widget: Hamming(7,4) ----------`.
- **O que fazer:** quando a síndrome aponta a posição p, destacar visualmente o bit p na grade (ex.: classe CSS de realce já no `<style>` ou nova `.bit.error`) além do texto; e permitir um botão "corrigir" que inverte o bit apontado e recomputa (demonstra a correção, não só a detecção). Adição de markup (botão) e CSS; lógica no mesmo IIFE.
- **Critério de aceite:** após inverter um bit, o widget realça a posição apontada pela síndrome e o botão "corrigir" zera a síndrome; entrada `1011` sem erro mostra síndrome 0 e nenhum realce.

### Novos widgets

#### B4 — Widget: enquadramento — byte/​bit stuffing interativo (média)
- **Âncora:** §3.1 não tem widget hoje. Inserir novo `<div class="widget">` ao final de §3.1, imediatamente **antes** de `<p class="source-ref">…§3.1…</p>`. CSS no `<style>`, lógica em novo IIFE no `<script>`.
- **O que fazer:** input de uma cadeia de bytes (ou bits); toggle byte stuffing (PPP, flag `0x7E`/escape `0x7D`) vs bit stuffing (HDLC, flag `01111110`, insere 0 após cinco 1s). Mostra a saída com os bytes/bits inseridos destacados. Conceito ensinado: por que o stuffing garante delimitação inequívoca.
- **Contrato de markup:** `<div class="widget">` com input + dois botões de modo (reusar classe `.tab-buttons`) + `<output>`; IIFE isolado.
- **Critério de aceite:** no modo bit stuffing, entrada com seis 1s consecutivos mostra um 0 inserido após o quinto 1; no modo byte stuffing, um `0x7E` nos dados aparece precedido de `0x7D`; widget independente dos demais (sem colisão de IDs).

#### B5 — Widget: comparador de métodos de enquadramento `data-tabs` (baixa)
- **Âncora:** inserir após B4 em §3.1 (ou, se B4 não for feito, ao final de §3.1 antes da `source-ref`).
- **O que fazer:** tabela `data-tabs` comparando os 4 métodos de enquadramento (contagem de bytes, byte stuffing, bit stuffing, violação de codificação física) nas dimensões: overhead, robustez a erro de sincronização, granularidade (byte/bit), exemplo real. Usa o helper `data-tabs` de `widgets.js` (já existente) — sem JS novo.
- **Critério de aceite:** widget `data-tabs` funcional (abas alternam painéis); 4 métodos cobertos; conteúdo consistente com a prosa de §3.1; conta como `widget` no verificador.

### Novos exercícios (orçamento: +2, total final 12)

#### B6 — Exercício: interleaving contra rajadas (média)
- **Âncora:** `<section class="exercises">`, inserir como novo `<div class="quiz" data-quiz>` (múltipla escolha) após o exercício 5 ou ao final, renumerando apenas se desejado (renumeração é opcional — não obrigatória para evitar tocar texto de outros exercícios; preferir **anexar ao final** sem renumerar para zero conflito).
- **O que fazer:** pergunta sobre por que computar paridade por coluna e transmitir por linha (interleaving) permite detectar uma **rajada** de comprimento ≤ n, enquanto um único bit de paridade detecta rajada longa com probabilidade só 0,5.
- **Critério de aceite:** `data-quiz` com 4 alternativas, 1 `data-correct`, `<div class="explanation">`; contagem total `data-quiz`+`data-reveal` = 11 (se só B6) ou 12 (com B7); verificador `OK` (5–12).

#### B7 — Exercício: temporizadores/NAK ou produto banda-atraso numérico (baixa)
- **Âncora:** `<section class="exercises">`, anexar como novo `<div class="quiz" data-reveal>` ao final (sem renumerar os existentes).
- **O que fazer:** uma de duas opções (escolher a que melhor complementa): (i) `data-reveal` pedindo para calcular o tamanho de janela ideal w = 2·BD+1 para um enlace concreto (ex.: 50 kbps, RTT 500 ms, quadro 1000 bits) e justificar; ou (ii) explicar por que o `ack_timer` auxiliar deve ser bem mais curto que o timer de retransmissão de dados (liga-se a A1).
- **Critério de aceite:** novo exercício com `reveal-btn` + `<div class="answer">`; **total de `data-quiz`+`data-reveal` ≤ 12** (com B6+B7 = 12, no limite); verificador `OK`.

---

## Resumo de prioridades

| ID | Workstream | Prioridade | Tipo |
|----|-----------|-----------|------|
| A1 | A — Conteúdo | alta | Prosa §3.4 (timers em software + ajuste timeout) |
| A2 | A — Conteúdo | média | Prosa §3.4 (MAX_SEQ no GBN) |
| A3 | A — Conteúdo | baixa | Prosa §3.4 (ACK cumulativo/​buffers) |
| A4 | A — Conteúdo | baixa | Prosa §3.2 (escolha de polinômio CRC) |
| B1 | B — Widgets | alta | Melhoria CRC (verificação no destino) |
| B2 | B — Widgets | média | Melhoria janela deslizante (lane de ACKs) |
| B3 | B — Widgets | baixa | Melhoria Hamming (realce + corrigir) |
| B4 | B — Widgets | média | Novo widget enquadramento (stuffing) |
| B5 | B — Widgets | baixa | Novo widget tabela enquadramento (`data-tabs`) |
| B6 | B — Exercícios | média | Novo exercício interleaving (+1 quiz) |
| B7 | B — Exercícios | baixa | Novo exercício banda-atraso/​timer (+1 reveal) |

**Restrição de orçamento:** atual = 10 exercícios (6 quiz + 4 reveal). B6 + B7 → **12** (no limite ≤12). Se ambos forem implementados, nenhum outro exercício pode ser adicionado.

**Garantia anti-conflito:** A insere apenas antes do primeiro widget de cada seção; B insere widgets apenas após o último widget existente e exercícios apenas anexados ao final; melhorias de widget de B são no `<script>`/`<style>`/marcação de widget, regiões que A nunca toca.
