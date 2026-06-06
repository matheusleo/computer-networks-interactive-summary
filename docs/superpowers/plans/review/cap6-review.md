# Revisão — Capítulo 6: A Camada de Transporte

> Plano de revisão para `chapters/cap6.html` (branch `review/summary`). Capítulo gerado por modelo mais fraco que os caps. 1–5 → escrutínio extra; **refatoração leve de prosa/widgets é permitida** (itens marcados REFACTOR), mas **sem deletar seções inteiras**.

## Contexto e restrições

- Total atual de exercícios (`data-quiz` + `data-reveal`): **10** → restam **2 slots** (teto = 12). Workstream B só pode **acrescentar** exercícios (append).
- Toda prosa em pt-BR. Usar somente o design system existente (`assets/styles.css`, `assets/widgets.js`, e os estilos inline já presentes no `<head>`).
- **Dois workstreams paralelos, mesmo arquivo, sem conflito:**
  - **Workstream A — Conteúdo:** edita apenas a *prosa expositiva* (`<p>`, `<ul>`, `<ol>`, `<h3>`) que vem **antes** dos widgets/`source-ref` de cada seção. Não toca markup de widget, scripts, nem a seção de exercícios.
  - **Workstream B — Widgets & Exercícios:** edita apenas markup de widget, `<script>`, `<style>` no `<head>`, e a seção `<section class="exercises">` (append). Não toca prosa expositiva.
- A fronteira de território é nítida: A = parágrafos antes de cada `<div class="widget">` / `<p class="source-ref">`; B = de `<div class="widget">` em diante + bloco `exercises`. Os dois widgets inline (handshake, cwnd) vivem **dentro** das seções 6.2 e 6.5 mas são território de B; A nunca edita as âncoras dentro de `id="handshakeWidget"` ou `id="cwndWidget"`.

---

## Achados de acurácia (verificados contra o PDF)

Páginas do livro = páginas do PDF − 24. Lotes lidos: PDF 539–558 (§6.2–6.3), 599–618 (§6.5 cong. + §6.6), 619–634 (§6.6–6.8).

As 6 afirmações mais carga-pesada verificadas:

1. **Sequência do three-way handshake** — ✓ correto. Livro Fig. 6-11(a): `CR(seq=x) → ACK(seq=y,ACK=x) → DATA(seq=x,ACK=y)`; livro p.516 confirma a redação. O widget usa rótulos TCP (`SYN`/`SYN+ACK`/`ACK` com `x+1`/`y+1`), o que é coerente com §6.5 do próprio livro (p.552+). **Sem erro.**

2. **Reação a timeout vs 3 ACKs duplicados** — ✓ correto. Livro p.576: timeout → ssthresh = cwnd/2, cwnd reinicia, slow start (Tahoe). Livro p.578–579: 3 dup-ACKs → fast retransmit, fast recovery (Reno), ssthresh = metade, cwnd retoma do novo ssthresh (não de 1). Prosa e widget batem na ideia geral. **Ver achado 5 (discrepância numérica fast recovery).**

3. **Crescimento do slow start** — ⚠ **IMPRECISÃO (prioridade alta).** Livro Fig. 6-44 e p.575–576: slow start parte de **cwnd = 1 segmento** e dobra a cada RTT. A prosa do cap. (§6.5.7 item 1) diz "começa com cwnd pequena (**≤4 segmentos**)". O livro de Tanenbaum descreve o valor clássico = 1 MSS; "janela inicial maior" é só mencionado como "minor adjusted choices". O widget está correto (inicia em 1). **Corrigir prosa para 1 MSS** (pode citar que implementações modernas usam IW maior, mas o valor canônico do livro é 1).

4. **Produto banda-atraso** — ✓ correto. Livro p.597: BDP = banda × RTT (bits); exemplo transcontinental 1 Gbps × 40 ms = 40 Mbit = 5 MB; janela 64 KB ≈ 1,3%. Cap. §6.6.6 e exercício 8 batem exatamente. **Sem erro.**

5. **Nagle / silly window** — ✓ correto. Livro (§6.5.9) e a prosa+exercício 7 do cap. descrevem Nagle (emissor: 1 segmento pequeno pendente) e Clark (receptor: não anuncia janela < ½ buffer ou < 1 MSS). **Sem erro.** Porém ver achado 5b.

6. **Two-army problem** — ✓ correto. Livro p.518–520: nenhum protocolo resolve em canal não confiável; última mensagem sempre incerta; troca "atacar"→"desconectar". Cap. §6.2.3 e exercícios 2 batem. **Sem erro.**

Achados adicionais relevantes:

- **5b. Discrepância fast recovery prosa × widget (prioridade média, REFACTOR).** A prosa (§6.5.7 item 4) diz "com fast recovery, **cwnd = ssthresh + 3 MSS**" (inflação RFC-2581/Reno), mas o **widget** (`injectDupAck`) e o próprio livro de Tanenbaum (p.579: "congestion window is set to the new slow start threshold") usam **cwnd = ssthresh**. Os dois estão tecnicamente corretos em fontes diferentes, mas dentro do mesmo capítulo geram contradição com o widget. Alinhar a prosa ao modelo do livro (cwnd = ssthresh) e, se quiser, mencionar a inflação `+3 MSS` como detalhe de implementação entre parênteses.

- **6.6 está fiel mas pode ser mais completa (prioridade média).** §6.6 deve ter tratamento FULL (syllabus). Está bem coberta (problemas, medição, host design, fast path/header prediction, header compression/ROHC, LFN). Faltam dois pontos do livro: (a) **timing wheel** (Fig. 6-53, p.593) — esquema eficiente de gerência de timers, não mencionado; (b) o **fast path receptor** usa busca da conexão por hash table com cache do último registro (p.592) — a prosa só fala do lado emissor. Expansão opcional.

- **DTN (§6.7) — ✓ fiel.** store-carry-forward, bundle, custody transfer, RFC 4838 (arquitetura) e RFC 5050 (Bundle Protocol), Fall 2003, message switching, convergence layers, bloco primário (Version=6, Flags, Dest, Source, Report, Custodian, Creation, Lifetime, Dictionary) + payload. A afirmação "dobra a capacidade efetiva" bate com Laoutaris et al. (2009). **Sem erro.** Pequeno ajuste de redação possível (ver A-7).

- **Erro de português (prioridade baixa):** §6.7.1 "armazenam as mensagens em persistente (disco ou flash)" — falta substantivo ("em memória persistente").

---

## Hand-trace dos widgets (corretude algorítmica)

### Widget cwnd (`id="cwndWidget"`, script linhas ~293–418)
- `step()` slow start: `cwnd = min(cwnd*2, ssthresh)` → 1,2,4,8,16,32; ao atingir ssthresh=32 muda para `phase='ca'`; depois `cwnd += 1` (linear). **Exponencial em SS e linear em CA — correto.**
- `injectTimeout()`: `ssthresh = max(floor(cwnd/2),2); cwnd=1; phase='ss'`. **Correto (Tahoe).**
- `injectDupAck()`: `ssthresh = max(floor(cwnd/2),2); cwnd=ssthresh; phase='ca'`. **Correto pelo modelo do livro** (retoma do ssthresh, evita slow start). Diverge da prosa — ver achado 5b.
- **Nits visuais (prioridade baixa, B):** (1) a aresta de queda que entra no ponto de evento não fica vermelha, porque o loop de render colore por `a.event` (ponto anterior) e não por `b.event`; só o ponto-bolinha fica colorido. (2) Após timeout/dupack, clicar "Continuar" (que é o mesmo `cwndRun`) retoma `step()` corretamente, mas o botão "Injetar 3 dup-ACKs" não exige que a conexão esteja em CA — injetar em SS produz curva fisicamente estranha (dup-ACK durante slow start). Aceitável, mas pode-se desabilitar ou avisar.

### Widget handshake (`id="handshakeWidget"`, script linhas ~111–140)
- 8 passos: SYN / SYN+ACK / ACK / DATA / FIN / ACK / FIN / ACK. Rótulos de estado (`labels[]`) descrevem SYN-SENT, SYN-RCVD, ESTABLISHED, half-closed, TIME-WAIT — **coerente com TCP**.
- `ack=x+1` / `ack=y+1`: correto para TCP (SYN consome 1 byte de sequência). **Correto.**
- Botão "Por que não two-way?" alterna `hsWhyBox` — texto correto sobre duplicados atrasados. **Sem erro.**
- **Nit (prioridade baixa, B):** o passo 4 ("DATA … conexão estabelecida") usa o mesmo estilo de seta que os segmentos de controle; ok. Nenhum bug funcional.

---

# Workstream A — Conteúdo (prosa expositiva)

> Território: parágrafos/listas antes dos widgets e `source-ref` de cada seção. Não tocar markup de widget nem `exercises`.

### A-1 (ALTA) — Corrigir valor inicial do slow start
- **Âncora (única):** `<li><strong>Slow start</strong> — começa com cwnd pequena (≤4 segmentos); a cada ACK recebido, cwnd cresce em 1 MSS, dobrando a cada RTT (crescimento exponencial). "Slow" só em comparação ao esquema anterior que enviava a janela inteira de vez.</li>`
- **Fazer:** trocar "começa com cwnd pequena (≤4 segmentos)" por "começa com cwnd = 1 MSS (implementações modernas usam um valor inicial um pouco maior)"; manter o resto. Garantir consistência com o widget, que inicia em 1.
- **Critério de aceite:** prosa afirma cwnd inicial = 1 MSS; não há mais "≤4 segmentos"; coerente com Fig. 6-44 (PDF p.575) e com o widget.

### A-2 (MÉDIA, REFACTOR) — Alinhar fast recovery (cwnd = ssthresh)
- **Justificativa:** prosa contradiz o widget e o modelo do próprio livro (Tanenbaum p.579).
- **Âncora (única):** `— <em>3 ACKs duplicados (fast retransmit)</em>: o segmento perdido é retransmitido imediatamente; ssthresh = cwnd/2; com <strong>fast recovery</strong> (TCP Reno), cwnd = ssthresh + 3 MSS e o ack clock continua, evitando slow start exceto quando um timeout ocorre.`
- **Fazer:** reescrever para "…ssthresh = cwnd/2; com <strong>fast recovery</strong> (TCP Reno), a janela retoma a partir do novo ssthresh (em vez de reiniciar em 1), mantendo o <em>ack clock</em> ativo e evitando slow start, exceto quando ocorre um timeout. (Implementações RFC 2581 inflam temporariamente a janela em +3 MSS durante a recuperação.)"
- **Critério de aceite:** a frase principal diz cwnd retoma do ssthresh (igual ao `injectDupAck`); a inflação +3 MSS aparece só como detalhe parentético; sem contradição com o widget.

### A-3 (MÉDIA) — Registrar ssthresh inicial "alto" em 6.5.7
- **Âncora (única):** `<li><strong>Limiar (ssthresh)</strong> — quando cwnd cruza o limiar, passa ao modo aditivo.</li>`
- **Fazer:** expandir para mencionar que o ssthresh é inicializado com um valor arbitrariamente alto (limitado pela janela de fluxo) e só passa a valer após a primeira perda — quando ssthresh = cwnd/2 (PDF p.576). Acrescentar que, ao cruzar o limiar (de baixo para cima), a conexão troca de slow start para aumento aditivo.
- **Critério de aceite:** prosa explica ssthresh inicial alto e a regra ssthresh = cwnd/2 na perda; ainda 1 frase/parágrafo curto, sem virar widget.

### A-4 (MÉDIA) — Expandir 6.5.6 Gerência de Timers (Jacobson/Karn fiel)
- **Âncora (única):** começo do parágrafo `O timer mais crítico é o <strong>RTO (Retransmission TimeOut)</strong>.` (parágrafo único da §6.5.6).
- **Fazer:** verificar contra o livro a fórmula RTO = SRTT + 4×RTTVAR e os fatores α/β. **Atenção:** a prosa atual escreve "α=7/8" para o SRTT e "β=3/4" para o RTTVAR, e rotula RTTVAR como "variância". No livro, SRTT usa α≈7/8 (peso do histórico) e RTTVAR é o **desvio médio** (mean deviation), não a variância estatística. Ajustar a redação para "RTTVAR (desvio médio do RTT)" e confirmar/qualificar os pesos como aproximações didáticas. Manter Karn (não atualizar com acks de retransmissão) e exponential backoff.
- **Critério de aceite:** RTTVAR descrito como desvio médio (não "variância"); RTO = SRTT + 4·RTTVAR mantido; Karn e backoff preservados; sem inventar números além dos do livro.

### A-5 (MÉDIA) — Expandir 6.6 com timing wheel e fast path do receptor
- **Tratamento FULL exigido pelo syllabus.** Dois pontos do livro estão ausentes.
- **Âncora 1 (única):** fim do parágrafo de §6.6.4 `Com todas as otimizações, TCP/IP pode rodar a 90% da velocidade de uma cópia local de memória.`
- **Fazer 1:** após essa frase, acrescentar 1–2 frases sobre o lado **receptor** do fast path: localização do registro de conexão via tabela hash das 4-tuplas com cache do último registro usado (Clark et al. 1989, ~90% de acerto), e que o checksum é calculado durante a cópia ao usuário (PDF p.592).
- **Âncora 2 (única):** parágrafo de abertura de §6.6 `Desempenho em redes de computadores é mais arte do que ciência.` OU criar um `<h3>` curto. Preferir **acrescentar um parágrafo** ao fim de §6.6.3 (host design) ou de §6.6.4 mencionando a **timing wheel** (Fig. 6-53, PDF p.593) como esquema O(1) de gerência de timers quando o intervalo máximo é limitado, contrastando com a lista ligada ordenada O(n).
- **Critério de aceite:** §6.6 menciona (a) fast path do receptor com hash+cache e checksum-na-cópia, e (b) timing wheel; ambos com citação coerente às páginas; prosa pt-BR, sem novos widgets.

### A-6 (BAIXA) — Corrigir português em 6.7.1
- **Âncora (única):** `os nós armazenam as mensagens em persistente (disco ou flash)`
- **Fazer:** trocar por "os nós armazenam as mensagens em memória persistente (disco ou flash)".
- **Critério de aceite:** frase gramaticalmente correta.

### A-7 (BAIXA) — Precisar message switching / analogia postal em 6.7.1
- **Âncora (única):** `A solução é uma arquitetura radicalmente diferente: as <strong>DTN (Delay-Tolerant Networks)</strong>, também chamadas de <em>Disruption-Tolerant Networks</em>.`
- **Fazer:** acrescentar 1 frase de que o modelo é uma forma de **comutação de mensagens** (message switching) e que a entrega "é como o correio/e-mail, não como a comutação de pacotes em roteadores" (PDF p.600–601, Tanenbaum usa exatamente essa analogia).
- **Critério de aceite:** termo "comutação de mensagens" e analogia postal/e-mail presentes; coerente com o livro.

### A-8 (BAIXA) — Conferir "≥150 ms" do VoIP é só na resposta-modelo (exercício) — N/A para A
- Apenas nota: a métrica "> 150 ms" aparece no exercício 9 (território B). A não edita. Listado aqui só para evitar duplicação de esforço.

**Resumo Workstream A:** 7 itens acionáveis (1 alta, 4 média, 2 baixa) + 1 nota.

---

# Workstream B — Widgets & Exercícios

> Território: markup de widget, `<script>`, `<style>` no `<head>`, e `<section class="exercises">` (somente append; teto 12, restam 2 slots).

### B-1 (MÉDIA) — Coerência cwnd: rótulo de fase no início e legenda fast recovery
- **Âncora (markup, única):** `<div class="cwnd-readout" id="cwndReadout">RTT: — | cwnd: — | ssthresh: —</div>`
- **Fazer:** nada na fórmula (já correta). Melhorar o feedback textual: garantir que o readout mostre a **fase atual** ("slow start" / "aumento aditivo" / "fast recovery") além de cwnd/ssthresh, para reforçar a leitura. Ajuste pequeno em `step()`/`injectDupAck()`/`injectTimeout()` para incluir `state.phase` legível no `textContent`.
- **Critério de aceite:** ao simular, o readout nomeia a fase corrente; comportamento numérico inalterado; alinhado à prosa corrigida em A-2 (fast recovery retoma do ssthresh).

### B-2 (BAIXA) — Corrigir cor da aresta de queda no render do cwnd
- **Âncora (script, única):** trecho do loop de path `ctx.strokeStyle = (a.phase==='ss') ? '#4fb3a9' : '#e0a458'; if(a.event==='timeout'||a.event==='dupack'){ ctx.strokeStyle='#d9534f'; }`
- **Fazer:** colorir a aresta de vermelho quando o **ponto de destino** `b` for evento (`b.event`), não apenas `a.event`, para que a queda vertical (CA/SS → ponto de perda) apareça em vermelho.
- **Critério de aceite:** a aresta que desce até o ponto de timeout/dup-ACK é desenhada em `--wrong`; demais arestas inalteradas.

### B-3 (BAIXA) — Guardar injeção de dup-ACK fora de estado plausível
- **Âncora (script, única):** início de `function injectDupAck(){`
- **Fazer:** opcional — se `state.points.length < 2`, ignorar (não faz sentido injetar perda antes de qualquer crescimento). Não bloquear injeção em SS (didaticamente aceitável), mas evitar injeção no estado inicial puro.
- **Critério de aceite:** clicar dup-ACK/timeout no estado recém-resetado não gera curva degenerada; demais fluxos inalterados.

### B-4 (MÉDIA) — Novo exercício (slot 11): cálculo de slow start após k RTTs
- **Tema do syllabus** ("slow start math: cwnd after k RTTs") ainda não coberto numericamente nos exercícios.
- **Âncora (append):** inserir como `<div class="quiz" data-quiz>` imediatamente **antes** de `</section>` da `exercises` (após o exercício 10).
- **Fazer (markup contract):** múltipla escolha. Enunciado: "Uma conexão TCP inicia em slow start com cwnd = 1 MSS e ssthresh = 16 MSS. Sem perdas, qual é a cwnd ao fim do 5º RTT?" Alternativas: 16 MSS (correta — 1→2→4→8→16, atinge ssthresh no 4º→5º RTT e a partir daí é CA), 32 MSS, 5 MSS, 6 MSS. Explicação: dobra a cada RTT (1,2,4,8,16) até cruzar ssthresh=16; ao atingir 16 passa a aumento aditivo. Numerar como "11.".
- **Critério de aceite:** exercício válido pelo motor `data-quiz` (1 `data-correct`, `.explanation`); contagem total de exercícios = 11 (≤12); coerente com o widget cwnd.

### B-5 (MÉDIA) — Novo exercício (slot 12): portas vs endereços / multiplexação
- **Tema do syllabus** ("ports vs addresses") não coberto explicitamente.
- **Âncora (append):** `<div class="quiz" data-quiz>` antes de `</section>`, após B-4.
- **Fazer (markup contract):** múltipla escolha. Enunciado sobre por que TCP/UDP precisam de portas além do endereço IP (NSAP). Correta: "O endereço IP identifica o host (NSAP); a porta (TSAP) identifica o processo, permitindo multiplexar várias conexões sobre o mesmo endereço." Distratores: "portas substituem o IP em redes NAT", "portas só existem no TCP", "portas garantem entrega ordenada". Explicação cita TSAP/NSAP (PDF p.509–510). Numerar como "12.".
- **Critério de aceite:** exercício válido; contagem total = 12 (no teto, **não ultrapassar**); B-4 e B-5 são os dois únicos appends permitidos.

### B-6 (BAIXA, opcional) — Numeração dos exercícios após append
- **Âncora:** os enunciados existentes numerados 1.–10.
- **Fazer:** garantir que os dois novos sigam a numeração (11., 12.). Não renumerar os existentes.
- **Critério de aceite:** numeração contínua 1–12 sem duplicatas.

**Resumo Workstream B:** 6 itens (3 média, 3 baixa). Acrescenta **2 exercícios** (total 10→12, no teto). Sem novos widgets canvas — os dois existentes são corretos; melhorias são de feedback/render. Nenhuma alteração de fórmula algorítmica (todas já verificadas corretas).

---

## Sequenciamento e verificação

- A e B podem rodar em paralelo: territórios disjuntos (A = prosa antes dos widgets; B = widgets/scripts/styles/exercises-append).
- Único ponto de atenção de merge: **A-1/A-2/A-3 (prosa de §6.5.7)** e **B-1 (readout do cwnd widget)** descrevem o mesmo conceito (fast recovery / fase). Não há sobreposição de linhas — A edita `<li>`/`<p>` da prosa; B edita o `<div class="cwnd-readout">` e o `<script>`. Coordenar apenas a *mensagem* (ambos devem dizer cwnd retoma do ssthresh).
- Ao final, rodar `python3 scripts/verify_chapter.py chapters/cap6.html` → esperar `OK` (checa 5–12 exercícios; com 12 ainda passa, pois o teto do verificador é 12).
- Conferir no navegador: widget cwnd nomeia a fase; queda de evento em vermelho; dois novos exercícios funcionam; prosa de slow start diz cwnd=1.
