# Revisão — Capítulo 5 (A Camada de Rede) — `chapters/cap5.html`

> Plano de melhorias **aditivas** para o resumo interativo do cap. 5. Nada é removido ou refatorado (exceto JS de widget, onde melhorias podem modificar o script do próprio widget). Toda prosa em pt-BR. Apenas o design system existente (`assets/styles.css`, classes `.widget`, `.quiz`, `.source-ref`, `data-tabs`, etc.).

## Estado atual (verificado)

- **6 `content-section`** (5.1–5.6), conclusão, exercícios, bibliografia (7 fontes — dentro do limite).
- **Widgets existentes:** Datagrama×VC (`data-tabs`), Dijkstra passo a passo (SVG), Vetor de distância / contagem ao infinito (com toggle split horizon), Calculadora CIDR, Demonstração de NAT. Mais 1 `data-quiz` inline em §5.4 (token bucket).
- **Orçamento `data-quiz`+`data-reveal`:** **11 em uso** (7 `data-quiz` + 4 `data-reveal`); o verificador exige 5–12. **Resta espaço para exatamente 1 exercício novo.** Qualquer exercício adicional além disso obriga a NÃO ultrapassar 12 — não há margem para mais de um.
- A prosa segue o livro de perto (spot-check PDF pp. 380–399 confirma fidelidade). As lacunas são pontuais.

## Achados principais

1. **§5.6.1 IPv4** descreve os campos do cabeçalho em prosa corrida densa, sem o explorador clicável de quadro que o padrão do projeto usa (cap. 4 tem "Explorador de quadro Ethernet"). Maior oportunidade de widget novo.
2. **§5.2.7 broadcast** e **§5.2.8 multicast** estão comprimidos vs o livro (RPF, spanning tree mínima, poda densa×esparsa, core-based trees) — expansão de prosa de baixo custo.
3. **§5.4.2 token bucket** tem boa prosa e fórmula, mas nenhum visual; o único `data-quiz` inline do capítulo já vive aqui. Visual de balde de fichas é candidato natural a widget novo (sem custo de orçamento de quiz).
4. **§5.6.2 longest-prefix match** é citado mas não demonstrado; a calculadora CIDR não cobre agregação/match de prefixo mais longo.
5. **§5.3 / §5.6** prosa sólida; melhorias ali são opcionais (baixa prioridade).

---

## Coordenação de paralelismo

As duas workstreams editam o **mesmo arquivo** sem colisão porque operam em territórios disjuntos:

- **Workstream A (Conteúdo):** edita **apenas** parágrafos de prosa (`<p>…</p>`) e cabeçalhos `<h3>` dentro de cada `content-section`, **antes** do(s) widget(s) e do `<p class="source-ref">` daquela seção. Nunca toca em `<div class="widget">`, no bloco `<script>` final, nem na seção `exercises`.
- **Workstream B (Widgets & Exercícios):** edita **apenas** markup de widget (`<div class="widget">…</div>`), o bloco `<script>` no fim do `<body>`, e a seção `exercises` (somente append de novo item de quiz). Nunca toca em parágrafos de prosa expositiva.

Regra de ouro para evitar conflito de `Edit`: A ancora em strings de prosa; B ancora em strings de markup de widget / `id` de elemento / comentário de script. As âncoras listadas abaixo são únicas (verificado por grep).

---

# Workstream A — Conteúdo (expansões de prosa)

> Território: prosa `<p>`/`<h3>` anterior aos widgets/`source-ref` de cada seção. Append/edit de parágrafos apenas.

### A1 — Expandir broadcast (RPF + spanning tree) — prioridade **média**
- **Âncora (única):** o parágrafo que começa em `Quando um host quer enviar a todos os outros (boletim meteorológico` (§5.2.7, linha ~118).
- **O que fazer:** acrescentar 1 parágrafo `<p>` logo após esse, detalhando o que o livro enfatiza e o resumo encurta: (a) por que o **reverse path forwarding** é eficiente e fácil — só reenvia se o pacote chegou pela linha normalmente usada *para alcançar a origem*, sem precisar de números de sequência nem lista de destinos; (b) a **spanning tree** gera o número mínimo absoluto de pacotes (ex. do livro: 14 pacotes via sink tree vs 24 por RPF), mas exige que cada roteador conheça uma árvore — disponível com estado de enlace, indisponível com vetor de distância.
- **Aceite:** novo `<p>` presente entre o parágrafo de métodos de broadcast e o `<h3>5.2.8`; cita "reverse path forwarding" e o contraste 14×24 pacotes; verificador continua `OK`.

### A2 — Expandir multicast (poda densa×esparsa, MOSPF/DVMRP/core-based) — prioridade **média**
- **Âncora (única):** o parágrafo iniciado por `Aplicações como jogos multiplayer ou vídeo ao vivo enviam a grupos` (§5.2.8, linha ~121).
- **O que fazer:** acrescentar 1 `<p>` após ele explicitando: grupos **densos** → partir de árvore de broadcast e **podar** enlaces sem membros (custo: `mn` árvores, uma por (origem,grupo)); grupos **esparsos** → **core-based trees** (uma árvore por grupo, economiza armazenamento, caminho nem sempre ótimo). Manter os exemplos MOSPF/DVMRP/PIM já citados, sem duplicá-los.
- **Aceite:** novo `<p>` antes do `<h3>5.2.9`; menciona poda, `mn` árvores e core-based trees; verificador `OK`.

### A3 — Detalhar campos-chave do cabeçalho IPv4 — prioridade **alta** (sincroniza com B1)
- **Âncora (única):** o parágrafo de §5.6.1 que começa em `Um datagrama IPv4 tem um cabeçalho (parte fixa de 20 bytes`.
- **O que fazer:** acrescentar 1 `<p>` curto **após** esse parágrafo, fechando lacunas que o widget B1 vai apontar: tamanho/posição de cada grupo de campos (palavra de 32 bits), por que o **Header checksum** é recalculado a cada salto (TtL muda), e a relação Identification+MF+Fragment offset na remontagem. Texto deve servir de legenda conceitual ao explorador clicável de B1.
- **Aceite:** novo `<p>` antes do `<h3>5.6.2`; cobre checksum-por-salto e o trio de fragmentação; verificador `OK`.
- **Nota de coordenação:** A3 escreve só prosa; B1 insere o `<div class="widget">` logo após o `<p class="source-ref">`/antes de `<h3>5.6.2` — territórios distintos, sem colisão.

### A4 — Nota sobre longest-prefix match em §5.6.2 — prioridade **baixa**
- **Âncora (única):** o parágrafo `<strong>CIDR (Classless InterDomain Routing):</strong>`.
- **O que fazer:** acrescentar 1 frase/`<p>` curto reforçando, com um mini-exemplo numérico em prosa, como o **prefixo mais longo** resolve sobreposição (ex.: 192.24.0.0/18 vs uma rota mais específica 192.24.12.0/22 → pacote para 192.24.12.5 segue o /22).
- **Aceite:** exemplo numérico de longest-prefix presente; verificador `OK`.

---

# Workstream B — Widgets & Exercícios

> Território: markup `<div class="widget">`, bloco `<script>` final, e append na seção `exercises`. Não toca prosa expositiva.

### B1 — NOVO widget: Explorador do cabeçalho IPv4 — prioridade **alta**
- **Conceito ensinado:** estrutura e propósito de cada campo do datagrama IPv4 (paridade com o "Explorador de quadro Ethernet" do cap. 4).
- **Âncora de inserção (única):** imediatamente após o `<h3>5.6.1 O protocolo IPv4</h3>` e seu parágrafo — antes do `<h3>5.6.2`. (Coexiste com a prosa de A3 sem sobreposição de edit.)
- **Contrato de markup:** `<div class="widget" id="ipv4-header-widget">` com `<h4>`, um `<svg>` (ou grid de `<div>` com `data-field`) representando as palavras de 32 bits do cabeçalho (Version, IHL, DiffServ/ECN, Total length, Identification, DF/MF/Offset, TtL, Protocol, Header checksum, Source, Destination), e um `<p class="result" id="ipv4-msg">`. Clicar num campo escreve em `#ipv4-msg` nome, tamanho em bits e função. Estilo via classes existentes; cores via vars CSS (`--accent`, `--surface-2`).
- **Script:** novo IIFE no bloco `<script>` final, padrão dos widgets atuais (`getElementById(...); if(!el) return;`). Inline, sem dependências.
- **Aceite:** cada campo clicável atualiza a legenda; widget aparece após §5.6.1; `grep 'class="widget"'` sobe de 6 para 7; verificador `OK`. (UI não verificável em browser aqui → declarar explicitamente "UI não verificada em browser".)

### B2 — NOVO widget: Visualização do token bucket — prioridade **média**
- **Conceito ensinado:** taxa média vs rajada; relação `S = B/(M−R)` de §5.4.2.
- **Âncora de inserção (única):** dentro de §5.4.2, **antes** do `data-quiz` `id="tb-quiz"` existente (que pertence ao orçamento de exercícios e fica intacto) — ou logo após o parágrafo da fórmula `A duração da rajada máxima a velocidade`.
- **Contrato de markup:** `<div class="widget" id="token-bucket-widget">` com sliders `<input type="range">` para B, R e M (rótulos `<label>`), um `<output>`/`#tb-out` mostrando `S` computado ao vivo, e uma barra/`<svg>` simples representando o nível de fichas no balde. Reusar `.widget input[type=range]` e `.widget output` já estilizados.
- **Script:** IIFE inline; recomputa `S = B/(M−R)` a cada `input` (tratar `M ≤ R` → "rajada ilimitada / sem limite de pico").
- **Aceite:** mover sliders atualiza `S` corretamente (conferir B=6,R=2,M=8 → S=1 s, batendo com o quiz vizinho); **não** adiciona `data-quiz`/`data-reveal` (não consome orçamento); verificador `OK`.

### B3 — Melhorar calculadora CIDR: agregação + longest-prefix — prioridade **média**
- **Conceito ensinado:** agregação de rotas (supernet) e regra do prefixo mais longo (§5.6.2).
- **Âncora:** widget `id="cidr-widget"` (markup) + seu IIFE `// ===== Widget: Calculadora de sub-redes CIDR =====` no `<script>`.
- **O que fazer (modificação aditiva ao JS do próprio widget — permitido):** adicionar um segundo modo/aba ou um campo extra: dado um endereço, listar quais de N prefixos candidatos casam e destacar o **mais longo** (match vencedor); opcionalmente, dado dois prefixos /n contíguos, mostrar o supernet /(n−1) agregado. Não remover a funcionalidade atual de máscara/rede/broadcast/hosts.
- **Aceite:** entrada de exemplo demonstra longest-prefix (ex.: 192.24.12.5 entre /18 e /22 → /22); cálculo original inalterado; verificador `OK`.

### B4 — Melhorar widget de contagem ao infinito: contador de trocas e topo "∞" visível — prioridade **baixa**
- **Conceito ensinado:** ritmo da convergência lenta vs contenção por split horizon (§5.2.4).
- **Âncora:** widget `id="dv-widget"` + IIFE `// ===== Widget: Vetor de distância — contagem ao infinito (A—B—C) =====`.
- **O que fazer:** melhoria opcional de UX no JS do próprio widget — destacar visualmente (cor `--wrong`) as células que incrementaram na última troca e exibir contador "Trocas: N" persistente, evidenciando o "sobe de 1 em 1". Sem mudar a lógica de roteamento já correta.
- **Aceite:** trocas destacam a mudança; toggle split horizon continua contendo a má notícia; verificador `OK`.

### B5 — NOVO exercício (ÚNICO espaço disponível no orçamento) — prioridade **alta**
- **Restrição rígida:** o capítulo está em **11** `data-quiz`+`data-reveal`; o teto do verificador é **12**. Adicionar **no máximo 1** exercício. **Não** criar mais de um sob nenhuma hipótese.
- **Âncora de inserção (única):** dentro de `<section class="exercises">`, imediatamente **antes** de `</section>` (após o exercício 10 / `data-reveal` da contagem ao infinito) — append puro.
- **Conteúdo recomendado (escolher 1):**
  - (preferido) `data-reveal` dissertativo sobre **IntServ × DiffServ** (por que o IntServ não escalou — estado por fluxo — e por que o DiffServ, baseado em classes/per-hop, escala) — cobre §5.4.5/5.4.6, hoje sem exercício; **ou**
  - `data-quiz` de múltipla escolha sobre **OSPF (estado de enlace, áreas, área 0) × BGP (vetor de caminho, política, AS path)**, distinguindo intradomínio de interdomínio (§5.6.6/5.6.7).
- **Contrato de markup:** seguir exatamente o padrão das linhas 297–385 (`<div class="quiz" data-reveal>` com `.question`, `.reveal-btn`, `.answer`; ou `data-quiz` com `ul.options`/`button[data-correct]`/`.explanation`). Numerar como "11.".
- **Aceite:** total `data-quiz`+`data-reveal` = **12** (≤12 OK); `python3 scripts/verify_chapter.py chapters/cap5.html` → `OK — all checks passed`.

---

## Resumo de contagem

| Workstream | Itens | Prioridade alta | média | baixa |
|---|---|---|---|---|
| A — Conteúdo | 4 (A1–A4) | A3 | A1, A2 | A4 |
| B — Widgets & Exercícios | 5 (B1–B5) | B1, B5 | B2, B3 | B4 |

**Orçamento de exercícios:** 11 → no máx. 12 (B5 é o único espaço). Widgets: 6 → 8 (B1, B2). Bibliografia: 7 fontes, não mexer.

## Verificação final (qualquer workstream que fechar por último)
```
python3 scripts/verify_chapter.py chapters/cap5.html   # esperar: OK — all checks passed
```
Conferir manualmente: `data-quiz|data-reveal` ≤ 12; sem `NEXT-SECTION`; prosa pt-BR; abrir no browser e exercitar B1/B2 (ou declarar "UI não verificada em browser").
