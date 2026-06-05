# Revisão do Capítulo 2 — A Camada Física (`chapters/cap2.html`)

> **Objetivo:** melhorias *aditivas* ao resumo interativo do Cap. 2. **Não remover nem refatorar**
> conteúdo existente. Toda prosa em pt-BR. Manter o design system (sem novos arquivos CSS; estilos
> inline de widget mínimos, reaproveitando variáveis de `assets/styles.css`).

## Estado atual (linha de base, verificado)

- **Seções de conteúdo:** 8 (`content-section` para §2.1–2.8). Conclusão + exercícios + bibliografia
  ao final. Cobertura geral fiel ao livro.
- **Widgets não-quiz:** 3 — *Calculadora Nyquist & Shannon* (`#nyquist-shannon`, ~linha 34, script
  inline ~47–67), *Comparador de meios de transmissão* (`#media-comparator`, `data-tabs`, ~linha 116)
  e *Multiplexação FDM vs TDM* (`#mux-toggle`, ~linha 206, `<style>` inline ~213–218, script ~219–252).
- **Exercícios:** **8** — 5 `data-quiz` (múltipla escolha: 1,2,3,4,8) + 3 `data-reveal`
  (dissertativas: 5,6,7), ~linhas 320–395.
- **Limite do verificador:** `5 <= count(data-quiz|data-reveal) <= 12`. **Folga = exatamente 4 novos
  exercícios** (8 atuais → no máximo 12). O Workstream B não pode exceder esse teto.
- **`source-ref` por seção (âncoras de fronteira):** §2.1 linha 69 · §2.2 linha 93 · §2.3 linha 163 ·
  §2.4 linha 183 · §2.5 linha 254 · §2.6 linha 279 · §2.7 linha 300 · §2.8 linha 311.
- **Treatment overrides do syllabus (Part 2):** 2.4 (satélites) e 2.7 (telefonia móvel) = **full**;
  2.8 (TV a cabo) = **intermediate** (3–5 parágrafos, sem widget). As demais subseções com `*` = breve.
  → A expansão de conteúdo deve respeitar isto: **não** criar widget/exercício dedicado para 2.8, e não
  inflar subseções marcadas como breves (mídia magnética, power lines, infravermelho, luz).

### Lacunas verificadas contra o PDF (spot-check pp. 113–118 = livro 89–94)

- §2.1: a prosa cobre bem Fourier/Nyquist/Shannon, mas **omite a relação quantitativa entre taxa de
  bits e número de harmônicos que sobrevivem** (Fig. 2-2 do livro: 9600 bps → só 2 harmônicos numa
  linha de voz; 38,4 kbps → 0). É a ponte concreta entre "banda limitada" e "modulação multinível", hoje
  só afirmada qualitativamente ("acima de ~38,4 kbps é inviável"). Bom alvo de expansão (A) + widget (B).
- §2.5.5: o CDMA é explicado em prosa, mas **sem o exemplo numérico** das chip sequences somando e do
  produto interno recuperando o bit — exatamente o que o tema de exercício "por que CDMA funciona" pede.
  Alvo de widget interativo (B).

## Regra de não-conflito entre os dois workstreams (CRÍTICO)

Os dois agentes editam o **mesmo arquivo em paralelo**. Para nunca tocarem as mesmas linhas:

- **Workstream A (Conteúdo)** edita **apenas dentro dos `<p>` de prosa** das `content-section`,
  inserindo `<p>` novos *imediatamente após* a âncora citada (um `<h3>` ou um `<p>` único existente),
  e **sempre ANTES** da `<p class="source-ref">` da seção. **A nunca toca:** blocos
  `<div class="widget">`, blocos `<style>`/`<script>` inline, a `<section class="exercises">`,
  a `<section class="bibliography">`, nem as linhas `source-ref`.
- **Workstream B (Widgets & Exercícios)** edita **apenas:** (1) novos blocos `<style>`/`<script>`
  e `<div class="widget">` inseridos *logo APÓS* uma `<p class="source-ref">` específica (início do
  bloco seguinte, fora da prosa que A altera); (2) a `<section class="exercises">` (append de novos
  `data-quiz`/`data-reveal` antes do `</section>`); (3) a `<section class="bibliography">` se precisar
  de fonte nova. **B nunca toca** os `<p>` de prosa interna das seções.
- As linhas `source-ref` são **pontos de fronteira**: A insere *antes* delas; B insere *depois* delas.
  Sem sobreposição.
- **Teto duro:** B adiciona no máximo **4** exercícios novos (8 → 12). Widgets não-quiz não contam para
  o teto, mas devem reusar as variáveis CSS existentes (`--accent`, `--accent-2`, `--surface`, etc.).

---

## Workstream A — Conteúdo (somente prosa, pt-BR)

> Cada item: inserir `<p>` novos logo após a âncora indicada (um trecho único já existente), antes da
> `source-ref` da seção. Nunca reescrever o parágrafo âncora. Nunca tocar widgets/exercícios/script.

### A1 — §2.1.3: tornar concreta a relação harmônicos × taxa de bits — **alta**
- **Âncora:** o `<p>` que termina em `…fica limitado a algo em torno de 13 Mbps. A calculadora abaixo`
  — inserir o novo `<p>` **antes** desse, logo após o `<p>` que define Shannon
  (`<code>capacidade = B · log₂(1 + S/N) bits/s</code>` … `nenhum esquema de codificação consegue superá-lo.`).
- **O quê:** 1 `<p>` explicando, com os números da Fig. 2-2 do livro, por que a banda limita a taxa:
  numa linha de voz com corte ~3000 Hz passam ~`3000/(b/8)` = `24000/b` harmônicos; a 9600 bps sobram
  só ~2 harmônicos (sinal muito deformado) e a 38,4 kbps, zero — daí a fronteira citada e a necessidade
  de modulação multinível (gancho para §2.5). Mencionar que o 1º harmônico de um stream de `b` bps é `b/8` Hz.
- **Aceitação:** novo `<p>` cita os ~2 harmônicos a 9600 bps e os 0 a 38,4 kbps; parágrafo âncora intacto;
  inserido antes da `source-ref` da §2.1; verificador continua verde.

### A2 — §2.2.5: explicitar a relação banda × distância e o limite de Shannon do cobre — **baixa**
- **Âncora:** `<h3>2.2.5 Fibra Óptica</h3>` — inserir após o `<p>` que termina em
  `…a fibra vence sem discussão.` (último `<p>` da subseção, antes da source-ref).
- **O quê:** 1 `<p>` curto contrastando *por que* o cobre esbarra em Shannon (atenuação cresce com a
  frequência e com a distância, derrubando a banda útil) enquanto a fibra tem perda quase plana ao longo
  de dezenas de km — reforçando a frase já existente "enquanto o cobre esbarra nos limites de Shannon".
  Sem repetir a tabela de comparação (que já está no widget).
- **Aceitação:** `<p>` novo presente; não duplica a lista de prós/contras já existente; source-ref intacta.

### A3 — §2.4.1: completar o orçamento de enlace / por que GEO exige potência e antenas grandes — **média**
- **Âncora:** o `<p>` que termina em `…daí a necessidade de criptografia, pois "todo mundo escuta tudo".`
  (segundo `<p>` da §2.4.1, antes da source-ref da §2.4).
- **O quê:** 1 `<p>` adicionando o que o livro detalha sobre GEO e hoje está ausente: a distância de
  35.800 km impõe forte atenuação de espaço livre, exigindo transponders potentes e antenas terrestres
  grandes (exceto VSAT, que usa hub); e a contrapartida do atraso de 270 ms para tráfego interativo
  (eco/latência em voz e em TCP). Mantém tratamento **full** de 2.4 alinhado ao syllabus.
- **Aceitação:** `<p>` novo cita atenuação de espaço livre + impacto do atraso em interatividade;
  parágrafos âncora intactos; antes da source-ref da §2.4.

### A4 — §2.7.1: detalhar o reuso de frequência e o padrão de 7 células — **média**
- **Âncora:** o `<p>` que começa em `<strong>handoff</strong> é o mecanismo central da mobilidade`
  (último `<p>` da §2.7.1) — inserir o novo `<p>` **antes** dele, logo após o `<p>` do AMPS que termina
  em `…paging …, acesso (setup) e voz.`.
- **O quê:** 1 `<p>` aprofundando o **reuso de frequência** (full em 2.7 pelo syllabus): por que células
  vizinhas não podem repetir frequências (interferência co-canal), como o agrupamento em conjuntos de 7
  com 2 células de guarda permite reusar o mesmo conjunto a distância segura, e por que dividir em
  microcélulas multiplica a capacidade ao custo de mais handoffs. Hoje a prosa cita "conjuntos de sete"
  sem explicar o porquê.
- **Aceitação:** `<p>` novo explica interferência co-canal + ganho de capacidade do reuso; parágrafos
  âncora intactos; antes da source-ref da §2.7.

### A5 — §2.5.1: nomear o critério de escolha de código de linha (banda × clock × DC) — **baixa**
- **Âncora:** `<h3>2.5.1 Transmissão em Banda Base</h3>` — inserir após o `<p>` único da subseção
  (termina em `…que canais com transformadores atenuam.`).
- **O quê:** 1 `<p>` curto sintetizando os **três critérios** que decidem um código de linha
  (eficiência de banda, presença de transições para recuperação de clock, ausência de componente DC) e
  mapeando cada código já citado (NRZ, Manchester, NRZI, 4B/5B, scrambling, AMI/8B10B) ao critério que
  resolve. Transforma a lista corrida atual em quadro mental claro, sem novo widget.
- **Aceitação:** `<p>` novo presente, sem reescrever a prosa âncora; source-ref da §2.5 intacta.

---

## Workstream B — Widgets & Exercícios

> B insere **após** as `source-ref` (widgets/estilos/scripts) e dentro da `<section class="exercises">`
> (novos quizzes). **Teto: +4 exercícios** (8 → 12). Reusar variáveis CSS existentes.

### Melhorias em widgets existentes

#### B1 — Calculadora Nyquist & Shannon: presets de cenários reais — **alta**
- **Âncora:** o `<div class="widget" id="nyquist-shannon">` (~linha 34) e seu `<script>` IIFE (~47–67).
  B edita **apenas** esse widget+script (A nunca toca widgets) — inserir botões de preset dentro do
  `<div>` (antes do `</div>`) e a lógica no IIFE (antes do `})();`).
- **O quê:** acrescentar 3–4 botões de preset que ajustam os sliders e disparam `upd()`: *Linha de voz*
  (B=3000, V=2, SNR=30), *ADSL curto* (B≈1e6, V=2, SNR=40), *Modem V.34* (B=3000, V=128, SNR=35). Mostra
  ao aluno quando Nyquist amarra (poucos níveis) vs quando Shannon amarra (ruído). Não alterar a fórmula
  nem o markup dos sliders existentes — apenas adicionar.
- **Aceitação:** clicar cada preset move os sliders e recalcula os 3 resultados; widget e exercícios
  pré-existentes inalterados; verificador verde (presets não são `data-quiz`).

#### B2 — Comparador de meios: adicionar coluna "atraso/latência típica" e aba "Satélite GEO" — **baixa**
- **Âncora:** `<div class="widget" id="media-comparator" data-tabs>` (~linha 116).
- **O quê:** (a) acrescentar uma linha `Atraso de propagação` em cada tabela existente (cobre/coax
  ~5 µs/km, fibra ~5 µs/km, rádio ~3 µs/km) — só novas `<tr>`, sem mexer nas existentes; (b) opcional:
  uma 5ª aba `Satélite (GEO)` (botão `data-tab="sat"` + `<div data-panel="sat" hidden>`) destacando o
  atraso de ~270 ms — conecta §2.3/§2.4. Reusa o engine `data-tabs` de `widgets.js`, sem JS novo.
- **Aceitação:** novas `<tr>`/aba renderizam; abas antigas continuam alternando; nenhum `data-quiz` novo.

### Novos widgets

#### B3 — Demonstração interativa de CDMA (chip sequences) — **alta**
- **Âncora:** inserir **logo após** `<p class="source-ref">…§2.5 (pp. 125–138)</p>` (~linha 254),
  **antes** do `</section>` da §2.5. Bloco completo = `<div class="widget" id="cdma-demo">` +
  `<style>` mínimo (cores via `--accent`/`--accent-2`/`--muted`) + `<script>` IIFE.
- **Conceito ensinado:** por que estações CDMA transmitem simultaneamente e o receptor recupera o bit
  por produto interno com a chip sequence (ortogonalidade de Walsh) — o tema de exercício do syllabus.
- **Contrato de markup:** widget puro (não usa `data-quiz`/`data-reveal`/`data-tabs`; lógica em IIFE
  inline, padrão dos widgets atuais). Estados controlados por checkboxes/botões nativos.
  - 2–3 estações (A, B, C) com chip sequences fixas de 4 chips em notação bipolar (ex.: códigos de Walsh
    ortogonais (+1+1+1+1), (+1−1+1−1), (+1+1−1−1)).
  - Para cada estação, um seletor: transmitir `1` (envia a sequência), `0` (envia a negada) ou
    silêncio (zeros).
  - O widget calcula e mostra: o **sinal somado** chip a chip no canal e, para cada estação ativa, o
    **produto interno normalizado** com sua sequência → recupera ±1 (o bit). Destacar visualmente que
    os termos cruzados zeram.
- **Aceitação:** alternar os bits das estações recomputa o vetor somado e os bits recuperados corretos
  (incl. caso com colisão de 2–3 estações); usa só variáveis CSS existentes; **não** incrementa a
  contagem de `data-quiz`/`data-reveal`.

#### B4 — Visualizador de harmônicos × taxa de bits (banda limitada) — **média**
- **Âncora:** inserir **logo após** `<p class="source-ref">…§2.1 (pp. 90–95)</p>` (~linha 69), antes do
  `</section>` da §2.1. (Fica depois do widget Nyquist&Shannon e da source-ref → território de B, sem
  conflito com A1, que insere na prosa antes da source-ref.)
- **Conceito ensinado:** complementa A1 visualmente — quantos harmônicos de um stream de `b` bps passam
  numa linha de voz (corte ~3000 Hz) e o que sobra do sinal.
- **Contrato de markup:** `<div class="widget" id="harmonics-demo">` com um `<input type="range">` para a
  taxa (300…38400 bps, presets da Fig. 2-2) + `<output>`; `<script>` IIFE calcula `1º harmônico = b/8 Hz`
  e `nº harmônicos = floor(3000/(b/8))`, exibindo a tabela bps→harmônicos viva. Opcional: barra simples
  em CSS (divs) representando harmônicos sobreviventes. Sem canvas obrigatório. Não usa `data-quiz`.
- **Aceitação:** mover o slider/clicar presets atualiza nº de harmônicos coerente com a Fig. 2-2
  (9600→2, 38400→0); reusa variáveis CSS; não conta para o teto de exercícios.

### Novos exercícios (máx. 4 — respeitar teto 8 → 12)

> Append dentro de `<section class="exercises">`, antes do `</section>` (~linha 395). Numerar 9, 10, 11, 12.

#### B5 — Ex. 9 (`data-quiz`): número de harmônicos / taxa em linha de voz — **alta**
- **Âncora:** após o `</div>` do exercício 8 (`#8 Sobre satélites…`), antes do `</section>`.
- **O quê:** múltipla escolha pedindo quantos harmônicos sobrevivem para um stream a 9600 bps numa linha
  de voz de 3000 Hz (resp.: ~2). Explicação remete ao widget B4 e à fórmula `b/8`. Conecta A1+B4.
- **Aceitação:** 1 `data-quiz` com `data-correct` na alternativa "≈2 harmônicos"; explicação correta.

#### B6 — Ex. 10 (`data-reveal`): CDMA numérico passo a passo — **alta**
- **Âncora:** após B5, antes do `</section>`.
- **O quê:** dissertativa: dadas 2 chip sequences ortogonais e os bits que duas estações enviam, mostrar
  na resposta o sinal somado e o produto interno recuperando cada bit. Casa com o widget B3 (tema
  "por que CDMA funciona" do syllabus).
- **Aceitação:** 1 `data-reveal` com `.reveal-btn` e `.answer` contendo o cálculo do produto interno.

#### B7 — Ex. 11 (`data-quiz`): FDM × TDM × CDMA — qual técnica descrita — **média**
- **Âncora:** após B6, antes do `</section>`.
- **O quê:** múltipla escolha que apresenta uma descrição ("todas transmitem o tempo todo em toda a
  banda, separadas por código") e pede a técnica (CDMA), com distratores FDM/TDM/STDM. Cobre o tema
  "FDM vs TDM vs CDMA".
- **Aceitação:** 1 `data-quiz`, `data-correct` em CDMA; explicação distingue as três.

#### B8 — Ex. 12 (`data-quiz`): ADSL × TV a cabo — meio dedicado vs compartilhado — **média**
- **Âncora:** após B7, antes do `</section>`.
- **O quê:** múltipla escolha sobre a diferença estrutural ADSL (local loop dedicado) × cabo (HFC, coax
  compartilhado por 500–2000 casas; banda efetiva cai com vizinhos ativos; exige criptografia). Cobre
  §2.8 (intermediate) e o trunk/hierarquia da PSTN tangencialmente. **Não** cria widget para 2.8
  (respeita o override intermediate).
- **Aceitação:** 1 `data-quiz`, `data-correct` na alternativa "cabo é meio compartilhado; ADSL é
  dedicado"; total de exercícios = **exatamente 12** (verificador no limite superior).

### Bibliografia (se necessário)

- B3/B4/B5/B6 não exigem fonte externa nova (todo o conteúdo está no Cap. 2). **Não** adicionar fontes
  só para preencher — a bibliografia já tem o capítulo + 6 externas, no limite do spec. Caso queira uma
  referência canônica para CDMA/Walsh, citar uma já-existente (o próprio Cap. 2) em vez de inflar a lista.

---

## Resumo de contagens

- **Workstream A (Conteúdo):** 5 itens — A1 (alta), A2 (baixa), A3 (média), A4 (média), A5 (baixa).
  Apenas `<p>` novos, inseridos antes das `source-ref`. Nenhuma seção nova; tratamento full/intermediate
  do syllabus preservado.
- **Workstream B (Widgets & Exercícios):** 8 itens — B1–B2 (melhorias em widgets), B3–B4 (2 widgets
  novos), B5–B8 (4 exercícios novos). **Total de `data-quiz`+`data-reveal` resultante: 12** (no teto).
- **Sem conflito de linhas:** A só toca prosa antes das source-ref; B só toca widgets/scripts/styles
  depois das source-ref, a seção de exercícios e (se preciso) a bibliografia. Fronteiras = linhas
  `source-ref`.
