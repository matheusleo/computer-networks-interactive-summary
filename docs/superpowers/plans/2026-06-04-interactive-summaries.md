# Interactive Computer Networks Summaries — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build 8 interactive HTML study summaries (one per chapter of Tanenbaum's *Computer Networks*, 5th ed.) in pt-BR, each with full chapter coverage, interactive widgets, 5–10 exercises, section-level source references, and a bibliography.

**Architecture:** Static site with shared assets. `index.html` links 8 chapter pages (`chapters/cap1.html` … `cap8.html`). Shared `assets/styles.css` and `assets/widgets.js` provide quiz machinery and layout; chapter-specific widgets live in inline `<script>` blocks inside each chapter page. One subagent implements one chapter, **strictly serialized** (chapter N+1 starts only after N is verified), reading the PDF in ≤20-page batches and writing HTML incrementally after each batch so no agent ever holds a whole chapter in context.

**Tech Stack:** Vanilla HTML5 + CSS + JS (no build step, no dependencies — open files directly in a browser). Python 3 stdlib for the verification script.

**Source material:** `Computer-Networks---A-Tanenbaum---5th-edition.pdf` (962 PDF pages). **PDF page = book page + 24** (verified: book p.1 = PDF p.25). The table of contents is on PDF pages 9–18 and lists every section with book page numbers — use it for the source references.

**Language rule:** All prose content in **Portuguese (pt-BR)**. Keep established technical terms in English where Brazilian usage does (e.g., *frame*, *sliding window*, *broadcast*, *socket*). Code, file names, CSS classes, JS identifiers: English.

---

## File structure

```
interactive-summary/
├── index.html                  # Landing page linking the 8 chapters (Part 0)
├── assets/
│   ├── styles.css              # Shared layout, typography, quiz + widget styling (Part 0)
│   └── widgets.js              # Generic quiz engine + reveal/tabs helpers (Part 0)
├── chapters/
│   ├── cap1.html … cap8.html   # One per chapter (Parts 1–8)
├── scripts/
│   └── verify_chapter.py       # Structural checks per chapter (Part 0)
└── docs/superpowers/plans/     # This plan
```

---

## Orchestration rules (read this before dispatching anything)

1. **Serial execution.** Dispatch ONE subagent per part. Part N+1 only starts after Part N's verification passes. Never run two chapter agents in parallel (they'd both hammer the PDF and you can't review incrementally).
2. **Lean subagent context.** Each subagent receives: (a) the path to this plan, (b) the instruction to read ONLY the "Common chapter workflow" section plus its own "Part N" section, (c) nothing else. Do **not** paste previous chapters' content into the prompt.
3. **Context-window discipline inside each subagent** (this is the core cost-control strategy):
   - Read the PDF only with explicit `pages` ranges, **max 20 pages per call**.
   - After each batch, **immediately write/append** the corresponding HTML sections to the chapter file, then move to the next batch. Never accumulate notes for the whole chapter before writing.
   - Never re-read PDF pages already processed. Never read other chapters' pages.
   - When appending, use `Edit` anchored on the literal marker `<!-- NEXT-SECTION -->` (kept at the insertion point until the chapter is done) instead of re-reading/re-writing the whole HTML file.
   - **Section treatment tiers.** Sections marked with `*` in the TOC are optional in the book and default to **brief** treatment (1–2 paragraphs). Exceptions per the user's syllabus are listed in each Part as **full** (treated like core sections) or **intermediate** (3–5 paragraphs explaining how the thing works, but no dedicated widgets or exercises). Unlisted unstarred sections are always full.
4. **Review checkpoint per part.** After a subagent reports done, the orchestrator runs `python3 scripts/verify_chapter.py chapters/capN.html` itself and spot-opens the file before dispatching the next part. An agent's summary is not proof of work.
5. **Subagents must invoke the `frontend-design:frontend-design` skill** before writing the first HTML, and follow the visual system defined in Part 0's CSS (do not invent a new design per chapter).
6. **Commits.** One commit at the end of each part: `feat(capN): resumo interativo do capítulo N — <title>`. Part 0 commits scaffolding as `feat(scaffold): shared assets, index and verifier`.

### Subagent prompt template (orchestrator: fill `{N}` and dispatch with the `Agent` tool, `subagent_type: general-purpose`)

```
You are implementing Part {N} of the plan at
docs/superpowers/plans/2026-06-04-interactive-summaries.md
(working dir: /Users/matheus/personal/ufmg/rc/interactive-summary).

Read ONLY these plan sections: "Common chapter workflow" and "Part {N}".
Follow them exactly, including the PDF batch ranges and the incremental-write
rule (write HTML after EVERY batch; never accumulate the whole chapter).
Invoke the frontend-design:frontend-design skill before writing the first HTML.
All prose in pt-BR. When done, run:
  python3 scripts/verify_chapter.py chapters/cap{N}.html
Fix any failures, commit as instructed, and report: sections written,
widgets built, exercise count, verifier output (verbatim).
```

---

## Common chapter workflow (applies to every Part 1–8)

Each chapter page MUST contain, in order (no literal headings "Introdução/Desenvolvimento/Conclusão" — this is structure, not labels):

1. `<header>` — chapter number + title (pt-BR), one-paragraph framing of the chapter.
2. One `<section class="content-section">` per book section (3.1, 3.2, …), each with:
   - `<h2>` with the section number and a pt-BR title.
   - Summary prose covering all subsections (`<h3>` per subsection where substantial).
   - A `<p class="source-ref">` citing the book section and book pages, e.g. `Fonte: Tanenbaum & Wetherall, 5ª ed., §3.4 (pp. 226–239)`. **One per section, not per paragraph.** Book page = PDF page − 24.
   - Interactive widgets where Part N specifies them.
3. `<section class="conclusion">` — chapter takeaways (the book's own "Summary" section is the basis).
4. `<section class="exercises">` — 5 to 10 exercises using the quiz engine from `assets/widgets.js` (markup contract defined in Part 0). Mix multiple-choice and "reveal answer" open questions. Cover the chapter's main points, not trivia.
5. `<section class="bibliography">` — `<ul>`: the book chapter itself plus 3–6 external sources (RFCs, Kurose & Ross, Cloudflare Learning Center, Wikipedia articles, IETF docs — real, searchable references only; never invent URLs).

**Per-batch loop** (the only allowed reading pattern):

- [ ] **Step A: Skeleton.** Create `chapters/capN.html` from the template in Part 0 (correct `<title>`, header, empty body with `<!-- NEXT-SECTION -->` marker before the conclusion placeholder).
- [ ] **Step B: TOC.** Read PDF pages 9–18 (one call) and extract YOUR chapter's section/subsection list with book page numbers. Keep only that list.
- [ ] **Step C: For each batch listed in Part N:** read the batch (`Read` with `pages`), then immediately `Edit` the chapter file at `<!-- NEXT-SECTION -->`, inserting the finished HTML for the sections that batch completed (keep the marker after the insertion). If a section spans two batches, write it after the second.
- [ ] **Step D:** Write conclusion, exercises (5–10), bibliography; remove the `<!-- NEXT-SECTION -->` marker.
- [ ] **Step E: Verify.** Run `python3 scripts/verify_chapter.py chapters/capN.html`. Expected: `OK — all checks passed`. Fix and re-run until green.
- [ ] **Step F: Browser sanity check.** `open chapters/capN.html` and confirm (or, if no browser access, state explicitly "UI not browser-verified").
- [ ] **Step G: Commit.** `git add chapters/capN.html && git commit -m "feat(capN): resumo interativo do capítulo N — <título>"`

---

## Part 0: Scaffolding (orchestrator or first subagent)

**Files:**
- Create: `index.html`, `assets/styles.css`, `assets/widgets.js`, `scripts/verify_chapter.py`
- Init: git repository (the directory is not a repo yet)

- [ ] **Step 1: Init repo**

```bash
git init && printf '.DS_Store\n' > .gitignore
```

- [ ] **Step 2: Create `assets/styles.css`**

```css
:root {
  --bg: #0f1419; --surface: #1a2128; --surface-2: #232b33;
  --text: #e6e1d7; --muted: #9aa5ad; --accent: #4fb3a9;
  --accent-2: #e0a458; --correct: #5cb85c; --wrong: #d9534f;
  --border: #2e3942; --max-w: 52rem;
}
* { box-sizing: border-box; }
body {
  margin: 0; background: var(--bg); color: var(--text);
  font: 17px/1.7 Georgia, 'Times New Roman', serif;
}
header.chapter-header, main { max-width: var(--max-w); margin: 0 auto; padding: 1rem 1.5rem; }
header.chapter-header { padding-top: 3rem; }
h1, h2, h3 { font-family: 'Helvetica Neue', Arial, sans-serif; line-height: 1.25; }
h1 { font-size: 2.2rem; color: var(--accent); }
h2 { font-size: 1.5rem; margin-top: 3rem; border-bottom: 1px solid var(--border); padding-bottom: .4rem; }
h3 { font-size: 1.15rem; color: var(--accent-2); }
a { color: var(--accent); }
code, pre { font-family: ui-monospace, 'SF Mono', Menlo, monospace; background: var(--surface); border-radius: 4px; }
code { padding: .1em .35em; font-size: .9em; }
pre { padding: 1rem; overflow-x: auto; }
.source-ref { font-size: .85rem; color: var(--muted); font-style: italic; border-left: 3px solid var(--accent); padding-left: .75rem; }
.widget { background: var(--surface); border: 1px solid var(--border); border-radius: 8px; padding: 1.25rem; margin: 1.5rem 0; }
.widget h4 { margin-top: 0; font-family: 'Helvetica Neue', Arial, sans-serif; color: var(--accent); }
.widget label { display: block; margin: .5rem 0 .2rem; font-size: .9rem; color: var(--muted); }
.widget input[type=range] { width: 100%; }
.widget output, .widget .result { font-weight: bold; color: var(--accent-2); }
.widget button, .quiz button {
  background: var(--accent); color: #08211e; border: 0; border-radius: 6px;
  padding: .45rem 1rem; font-size: .95rem; cursor: pointer; margin-top: .5rem;
}
.widget button:hover, .quiz button:hover { filter: brightness(1.15); }
/* Quiz engine (see widgets.js for behavior contract) */
.quiz { background: var(--surface); border: 1px solid var(--border); border-radius: 8px; padding: 1.25rem; margin: 1.5rem 0; }
.quiz .question { font-weight: bold; }
.quiz ul.options { list-style: none; padding: 0; }
.quiz ul.options li { margin: .4rem 0; }
.quiz ul.options button {
  background: var(--surface-2); color: var(--text); width: 100%; text-align: left;
  border: 1px solid var(--border); padding: .6rem .9rem;
}
.quiz ul.options button.correct { border-color: var(--correct); background: #1d3320; }
.quiz ul.options button.wrong { border-color: var(--wrong); background: #3a1f1f; }
.quiz .explanation, .quiz .answer { display: none; margin-top: .75rem; padding: .75rem; background: var(--surface-2); border-radius: 6px; font-size: .95rem; }
.quiz.answered .explanation, .quiz.revealed .answer { display: block; }
nav.toc, .chapter-nav { font-family: 'Helvetica Neue', Arial, sans-serif; }
.chapter-nav { display: flex; justify-content: space-between; margin: 3rem 0; }
table { border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: .92rem; }
th, td { border: 1px solid var(--border); padding: .45rem .6rem; text-align: left; }
th { background: var(--surface-2); }
@media (prefers-color-scheme: light) { /* keep dark; book-study vibe is intentional */ }
```

- [ ] **Step 3: Create `assets/widgets.js`**

```js
// Generic interactive machinery shared by all chapters.
// Chapter-specific widgets (calculators, simulators) live inline in each chapter page.

// ---- Quiz: multiple choice ----
// Markup contract:
// <div class="quiz" data-quiz>
//   <p class="question">1. Pergunta?</p>
//   <ul class="options">
//     <li><button data-correct>Alternativa certa</button></li>
//     <li><button>Alternativa errada</button></li>
//   </ul>
//   <div class="explanation">Por que a resposta é essa…</div>
// </div>
document.querySelectorAll('[data-quiz]').forEach(quiz => {
  quiz.querySelectorAll('.options button').forEach(btn => {
    btn.addEventListener('click', () => {
      if (quiz.classList.contains('answered')) return;
      quiz.classList.add('answered');
      btn.classList.add(btn.hasAttribute('data-correct') ? 'correct' : 'wrong');
      quiz.querySelectorAll('.options button[data-correct]')
          .forEach(c => c.classList.add('correct'));
    });
  });
});

// ---- Quiz: open question with reveal ----
// <div class="quiz" data-reveal>
//   <p class="question">2. Pergunta dissertativa?</p>
//   <button class="reveal-btn">Mostrar resposta</button>
//   <div class="answer">Resposta modelo…</div>
// </div>
document.querySelectorAll('[data-reveal]').forEach(quiz => {
  const btn = quiz.querySelector('.reveal-btn');
  if (btn) btn.addEventListener('click', () => quiz.classList.toggle('revealed'));
});

// ---- Tabs (used by comparison widgets, e.g., OSI vs TCP/IP) ----
// <div class="widget" data-tabs>
//   <div class="tab-buttons"><button data-tab="a" class="active">A</button><button data-tab="b">B</button></div>
//   <div data-panel="a">…</div><div data-panel="b" hidden>…</div>
// </div>
document.querySelectorAll('[data-tabs]').forEach(w => {
  w.querySelectorAll('[data-tab]').forEach(btn => {
    btn.addEventListener('click', () => {
      w.querySelectorAll('[data-tab]').forEach(b => b.classList.toggle('active', b === btn));
      w.querySelectorAll('[data-panel]').forEach(p =>
        p.hidden = p.dataset.panel !== btn.dataset.tab);
    });
  });
});
```

- [ ] **Step 4: Create `index.html`**

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Redes de Computadores — Resumo Interativo</title>
  <link rel="stylesheet" href="assets/styles.css">
</head>
<body>
  <header class="chapter-header">
    <h1>Redes de Computadores</h1>
    <p>Resumo interativo baseado em <em>Computer Networks</em>, Tanenbaum &amp; Wetherall, 5ª edição. Cada capítulo traz o conteúdo resumido, widgets interativos, exercícios e bibliografia.</p>
  </header>
  <main>
    <nav class="toc">
      <ol>
        <li><a href="chapters/cap1.html">Introdução</a></li>
        <li><a href="chapters/cap2.html">A Camada Física</a></li>
        <li><a href="chapters/cap3.html">A Camada de Enlace de Dados</a></li>
        <li><a href="chapters/cap4.html">A Subcamada de Controle de Acesso ao Meio</a></li>
        <li><a href="chapters/cap5.html">A Camada de Rede</a></li>
        <li><a href="chapters/cap6.html">A Camada de Transporte</a></li>
        <li><a href="chapters/cap7.html">A Camada de Aplicação</a></li>
        <li><a href="chapters/cap8.html">Segurança de Redes</a></li>
      </ol>
    </nav>
  </main>
</body>
</html>
```

- [ ] **Step 5: Create `scripts/verify_chapter.py`**

```python
#!/usr/bin/env python3
"""Structural verifier for chapter summary pages.
Usage: python3 scripts/verify_chapter.py chapters/capN.html
"""
import re, sys
from html.parser import HTMLParser

class TagBalanceChecker(HTMLParser):
    VOID = {"meta","link","br","hr","img","input","source","wbr"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors = [], []
    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID: self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in self.VOID: return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"unbalanced </{tag}> near line {self.getpos()[0]}")
        else:
            self.stack.pop()

def main(path):
    html = open(path, encoding="utf-8").read()
    errs = []
    checker = TagBalanceChecker(); checker.feed(html)
    if checker.stack: errs.append(f"unclosed tags: {checker.stack}")
    errs += checker.errors[:5]
    def count(pattern): return len(re.findall(pattern, html))
    checks = [
        (count(r'class="[^"]*content-section') >= 4, "needs >=4 content sections"),
        (count(r'class="source-ref"') >= 4, "needs >=4 source-ref citations"),
        (5 <= count(r'data-quiz|data-reveal') <= 12, "needs 5-10 exercises (data-quiz/data-reveal)"),
        (count(r'class="[^"]*bibliography') >= 1, "missing bibliography section"),
        (count(r'class="[^"]*conclusion') >= 1, "missing conclusion section"),
        (count(r'class="[^"]*widget') >= 2, "needs >=2 interactive widgets"),
        ('assets/styles.css' in html or '../assets/styles.css' in html, "missing shared stylesheet link"),
        ('widgets.js' in html, "missing shared widgets.js"),
        ('lang="pt-BR"' in html, "html lang must be pt-BR"),
        ('NEXT-SECTION' not in html, "leftover NEXT-SECTION marker"),
        (count(r'Tanenbaum') >= 2, "source refs must cite Tanenbaum"),
    ]
    errs += [msg for ok, msg in checks if not ok]
    if errs:
        print("FAIL:\n - " + "\n - ".join(errs)); sys.exit(1)
    print("OK — all checks passed")

if __name__ == "__main__":
    main(sys.argv[1])
```

- [ ] **Step 6: Verify the verifier fails on a missing/empty file**

Run: `python3 scripts/verify_chapter.py chapters/cap1.html`
Expected: traceback or `FAIL` (file doesn't exist yet) — confirms the gate is real.

- [ ] **Step 7: Commit**

```bash
git add -A && git commit -m "feat(scaffold): shared assets, index and verifier"
```

### Chapter page skeleton (used by every Part's Step A)

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Capítulo N — TÍTULO | Redes de Computadores</title>
  <link rel="stylesheet" href="../assets/styles.css">
</head>
<body>
  <header class="chapter-header">
    <p><a href="../index.html">← Índice</a></p>
    <h1>Capítulo N — TÍTULO</h1>
    <p><!-- parágrafo de abertura situando o capítulo --></p>
  </header>
  <main>
    <!-- NEXT-SECTION -->
    <section class="conclusion"><h2>Conclusão</h2></section>
    <section class="exercises"><h2>Exercícios</h2></section>
    <section class="bibliography"><h2>Bibliografia</h2><ul></ul></section>
    <nav class="chapter-nav">
      <a href="capPREV.html">← Capítulo anterior</a>
      <a href="capNEXT.html">Próximo capítulo →</a>
    </nav>
  </main>
  <script src="../assets/widgets.js"></script>
</body>
</html>
```
(Chapter 1 omits the prev link; chapter 8 omits the next link.)

---

## Part 1: Capítulo 1 — Introdução

**File:** Create `chapters/cap1.html` · **PDF pages:** 25–112 (book 1–88)
**Read batches (5):** `25-44`, `45-64`, `65-84`, `85-104`, `105-112`

**Sections to cover** (verify against TOC, PDF pp. 9–10): 1.1 Uses of Computer Networks · 1.2 Network Hardware (PAN/LAN/MAN/WAN/internetworks) · 1.3 Network Software (hierarquia de protocolos, serviços orientados/não orientados a conexão, primitivas) · 1.4 Reference Models (OSI, TCP/IP) · 1.5 Example Networks · 1.6 Network Standardization · 1.7 Metric Units · 1.8 Outline · 1.9 Summary.

**Treatment overrides (user syllabus):** despite the `*`, give **full** treatment to 1.4.4 (comparação OSI × TCP/IP), 1.4.5 (crítica ao OSI), 1.4.6 (crítica ao TCP/IP), 1.5.2 (redes de telefonia móvel 3G), 1.5.3 (802.11), 1.5.4 (RFID e redes de sensores), and all of 1.6 (Network Standardization, including 1.6.1–1.6.3). In practice, chapter 1 has no brief-tier sections.

**Required widgets (inline `<script>` in the page):**
1. **Explorador de camadas OSI vs TCP/IP** — two stacked-layer columns side by side (`data-tabs` or click-per-layer); clicking a layer shows its responsibility, example protocols, and the unit of data (PDU). Pure DOM, no canvas needed.
2. **Comutação de circuitos vs pacotes** — toggle widget showing the same message crossing a 4-node network: circuit mode (path reserved) vs packet mode (store-and-forward per hop), with a short text explaining latency/robustness trade-offs. CSS-animated boxes are enough.

**Exercise themes (pick 5–10):** difference network × distributed system; classify networks by scale; connection-oriented vs connectionless; OSI layer responsibilities; why TCP/IP model "won"; service × protocol distinction; metric units (Mbps vs MB/s).

Steps: follow the **Common chapter workflow** (A–G) with the batches above.

---

## Part 2: Capítulo 2 — A Camada Física

**File:** Create `chapters/cap2.html` · **PDF pages:** 113–216 (book 89–192)
**Read batches (6):** `113-132`, `133-152`, `153-172`, `173-192`, `193-212`, `213-216`

**Sections to cover:** 2.1 Theoretical Basis (Fourier, banda limitada, Nyquist, Shannon) · 2.2 Guided Media (par trançado, coax, power lines, fibra) · 2.3 Wireless (espectro, rádio, micro-ondas, infravermelho, luz) · 2.4 Satélites · 2.5 Modulação digital e multiplexação (banda base, banda passante, FDM/TDM/CDMA) · 2.6 PSTN · 2.7 Telefonia móvel · 2.8 TV a cabo · 2.9 Summary.

**Treatment overrides (user syllabus):** **full** treatment for 2.4 (satélites — GEO/MEO/LEO, vs fibra) and 2.7 (telefonia móvel — 1G/2G/3G, handoff, paging). **Intermediate** for 2.8 (TV a cabo): explain clearly how cable TV networking works — community antenna origins, HFC architecture, spectrum allocation for upstream/downstream, cable modems/DOCSIS, and the shared-medium contrast with ADSL — in 3–5 paragraphs, no widget needed. Remaining starred subsections: brief.

**Required widgets:**
1. **Calculadora Nyquist & Shannon** — sliders for bandwidth (Hz), níveis (V), SNR (dB); live-computed max data rate from both formulas (`C = 2B log2 V` and `C = B log2(1+S/N)`), showing which one binds.
2. **Comparador de meios de transmissão** — `data-tabs` table comparing par trançado / coax / fibra / rádio on alcance, taxa, custo, imunidade a ruído.
3. **Multiplexação FDM vs TDM** — visual toggle: same 3 users sharing a channel split by frequency bands vs time slots (CSS grid blocks).

**Exercise themes:** apply Nyquist/Shannon numerically; when fiber beats copper; why CDMA works (chip sequences); FDM vs TDM vs CDMA; trunk hierarchy of PSTN; handoff in cellular.

Steps: Common chapter workflow (A–G) with the batches above.

---

## Part 3: Capítulo 3 — A Camada de Enlace de Dados

**File:** Create `chapters/cap3.html` · **PDF pages:** 217–280 (book 193–256)
**Read batches (4):** `217-236`, `237-256`, `257-276`, `277-280`

**Sections to cover:** 3.1 Design Issues (enquadramento, controle de erro, controle de fluxo) · 3.2 Error Detection and Correction (Hamming, paridade, checksums, CRC) · 3.3 Elementary Protocols (utopia, stop-and-wait, PAR) · 3.4 Sliding Window Protocols (1-bit, Go-Back-N, Selective Repeat) · 3.5 Example Protocols (PPP, ADSL) · 3.6 Summary.

**Required widgets:**
1. **Calculadora de CRC passo a passo** — input: dados em binário + polinômio gerador (preset CRC-4 didático); shows the long-division XOR steps and the resulting frame. Implement the division in JS, render each step as a row.
2. **Simulador de janela deslizante** — Go-Back-N vs Selective Repeat toggle; user clicks "perder frame k" and watches which frames are retransmitted (timeline of sender/receiver events rendered as rows of boxes).
3. **Demonstração de código de Hamming(7,4)** — user types 4 data bits, widget computes parity bits; user can flip any bit and the widget locates the error.

**Exercise themes:** framing methods and byte stuffing; Hamming distance needed to detect/correct d errors; CRC computation; channel utilization of stop-and-wait (bandwidth-delay); GBN vs SR buffer/sequence trade-offs; PPP vs Ethernet framing.

Steps: Common chapter workflow (A–G) with the batches above.

---

## Part 4: Capítulo 4 — A Subcamada de Controle de Acesso ao Meio

**File:** Create `chapters/cap4.html` · **PDF pages:** 281–378 (book 257–354)
**Read batches (5):** `281-300`, `301-320`, `321-340`, `341-360`, `361-378`

**Sections to cover:** 4.1 Channel Allocation Problem · 4.2 Multiple Access Protocols (ALOHA, CSMA, CSMA/CD, sem colisão, limitado por contenção, wireless: MACA) · 4.3 Ethernet (clássica, comutada, fast/gigabit/10G*) · 4.4 Wireless LANs / 802.11 (PHY, MAC CSMA/CA, formato de quadro) · 4.5 Broadband Wireless (WiMAX) · 4.6 Bluetooth · 4.7 RFID · 4.8 Data Link Layer Switching (bridges, spanning tree, VLANs) · 4.9 Summary.

**Treatment overrides (user syllabus):** **intermediate** treatment for 4.5 (WiMAX: o que é, arquitetura, comparação com 802.11 e celular), 4.6 (Bluetooth: piconets, pareamento, perfis, formato de quadro em linhas gerais) and 4.7 (RFID: EPC Gen 2, como tags passivas funcionam, anticolisão) — 3–5 paragraphs each, no dedicated widgets or exercises. Remaining starred subsections: brief.

**Required widgets:**
1. **Gráfico de vazão ALOHA puro vs slotted** — JS-drawn curve (`S = G·e^{-2G}` vs `S = G·e^{-G}`) on a `<canvas>`, with a draggable slider for G showing throughput at that load.
2. **Simulador CSMA/CD com backoff exponencial binário** — two stations colliding; each retry shows the random slot choice window doubling (0..2^k−1), rendered as a timeline.
3. **Explorador de quadro Ethernet** — clickable frame diagram (preamble, MAC dest/src, type, payload, FCS); clicking a field explains its purpose and size.
4. **Problema do terminal escondido/exposto** — toggle diagram (A,B,C,D nodes with range circles) explaining why CSMA falls short in wireless and how RTS/CTS helps.

**Exercise themes:** ALOHA efficiency numbers; why CSMA/CD needs a minimum frame size (2τ); binary exponential backoff; hidden vs exposed terminal; switched vs classic Ethernet collision domains; spanning tree purpose; VLAN motivation.

Steps: Common chapter workflow (A–G) with the batches above.

---

## Part 5: Capítulo 5 — A Camada de Rede

**File:** Create `chapters/cap5.html` · **PDF pages:** 379–518 (book 355–494) — longest chapter, 140 pages
**Read batches (7):** `379-398`, `399-418`, `419-438`, `439-458`, `459-478`, `479-498`, `499-518`

**Sections to cover:** 5.1 Design Issues (datagrama vs circuito virtual) · 5.2 Routing Algorithms (shortest path, flooding, distance vector, link state, hierárquico, broadcast, multicast, anycast, ad hoc*) · 5.3 Congestion Control · 5.4 Quality of Service (token bucket, escalonamento, intserv/diffserv) · 5.5 Internetworking (tunelamento, fragmentação, MTU path discovery) · 5.6 Network Layer in the Internet (IPv4, endereçamento/CIDR/NAT, IPv6, ICMP, ARP, DHCP, OSPF, BGP) · 5.7 Summary.

**Required widgets:**
1. **Calculadora de sub-redes CIDR** — input IPv4 + prefix (`/x`); outputs máscara, endereço de rede, broadcast, faixa de hosts, nº de hosts. Validate input.
2. **Dijkstra passo a passo** — fixed 6-node weighted graph; "próximo passo" button highlights the node being finalized and current tentative distances table.
3. **Distance vector: contagem ao infinito** — 3-node line topology; button breaks the link and steps show the bad-news loop incrementing, then a toggle for split horizon fixing it.
4. **Demonstração de NAT** — table-based widget: internal host:port → translated external port; user "sends" a packet and the mapping row appears.

**Exercise themes:** datagram vs virtual circuit; link state vs distance vector; CIDR aggregation exercise (numeric); count-to-infinity; token bucket burst math; IPv4 vs IPv6 header; why BGP is policy- not performance-driven; NAT criticisms.

Steps: Common chapter workflow (A–G) with the batches above. With 7 batches, the incremental-write rule is non-negotiable here.

---

## Part 6: Capítulo 6 — A Camada de Transporte

**File:** Create `chapters/cap6.html` · **PDF pages:** 519–634 (book 495–610)
**Read batches (6):** `519-538`, `539-558`, `559-578`, `579-598`, `599-618`, `619-634`

**Sections to cover:** 6.1 Transport Service (primitivas, sockets) · 6.2 Elements of Transport Protocols (endereçamento, estabelecimento/encerramento de conexão, three-way handshake, two-army problem, controle de fluxo, multiplexação, recuperação de falhas) · 6.3 Congestion Control (alocação de banda, max-min fairness, AIMD) · 6.4 UDP (+ RPC, RTP*) · 6.5 TCP (segmento, handshake, gerenciamento de conexão, janela deslizante, timers, controle de congestionamento: slow start, AIMD, fast retransmit/recovery, SACK, CUBIC*) · 6.6 Performance Issues · 6.7 Delay-Tolerant Networking · 6.8 Summary.

**Treatment overrides (user syllabus):** **full** treatment for 6.6 (Performance Issues: problemas de desempenho, medição, projeto de host para redes rápidas, processamento rápido de segmentos, compressão de cabeçalho, protocolos para redes longas e gordas — bandwidth-delay product) and 6.7 (Delay-Tolerant Networking: arquitetura DTN, bundle protocol). Remaining starred subsections: brief.

**Required widgets:**
1. **Animação do three-way handshake** — step-through of SYN / SYN+ACK / ACK with sequence numbers shown, plus the FIN closing sequence; include the "por que não two-way?" explanation toggle (duplicatas atrasadas).
2. **Gráfico de congestion window** — `<canvas>` plot of cwnd over RTTs: slow start → ssthresh → congestion avoidance; buttons inject "timeout" vs "3 dup ACKs" and the curve reacts (reset vs fast recovery). This is the chapter's money widget — make it correct.
3. **Comparador UDP vs TCP** — `data-tabs` table: header size, conexão, confiabilidade, ordem, controle de fluxo/congestionamento, casos de uso.

**Exercise themes:** why three-way (delayed duplicates); two-army problem; ports vs addresses; AIMD convergence to fairness; slow start math (cwnd after k RTTs); timeout vs dup-ACK reactions; when UDP is the right choice; silly window syndrome / Nagle.

Steps: Common chapter workflow (A–G) with the batches above.

---

## Part 7: Capítulo 7 — A Camada de Aplicação

**File:** Create `chapters/cap7.html` · **PDF pages:** 635–786 (book 611–762) — 152 pages, the longest read
**Read batches (8):** `635-654`, `655-674`, `675-694`, `695-714`, `715-734`, `735-754`, `755-774`, `775-786`

**Sections to cover:** 7.1 DNS (namespace, registros de recursos, name servers, resolução) · 7.2 Electronic Mail (arquitetura, formatos/MIME, SMTP, IMAP/POP3, webmail) · 7.3 The World Wide Web (arquitetura, HTTP, páginas estáticas/dinâmicas, cookies, caching) · 7.4 Streaming Audio and Video (mídia digital, streaming sob demanda, ao vivo*, RTP/RTSP, VoIP) · 7.5 Content Delivery (Zipf, server farms, proxies, CDNs, P2P/BitTorrent, DHTs*) · 7.6 Summary.

**Treatment overrides (user syllabus):** 7.2 (Electronic Mail) gets **expanded coverage beyond the default**: besides the architecture overview, explain the user agent / message transfer agent split, message format and MIME types, the SMTP dialogue (with a short example exchange), submission vs final delivery, and IMAP vs POP3 trade-offs — but it does not need a dedicated widget. Remaining starred subsections: brief.

**Required widgets:**
1. **Resolução DNS passo a passo** — user "asks" for `www.exemplo.com.br`; step-through shows resolver → root → TLD `.br` → autoritativo, with iterative vs recursive toggle and cache hits on a second run.
2. **Anatomia de requisição/resposta HTTP** — clickable rendering of a real GET request and a 200 response (método, headers, status line, body); each line explains itself on click. Include a tab comparing HTTP/1.0, 1.1 (persistent connections) e cookies.
3. **CDN vs servidor de origem** — map-style diagram: 3 clients in different regions fetching from 1 origin vs nearest CDN edge, with latency labels.

**Exercise themes:** recursive vs iterative resolution; DNS record types (A, MX, CNAME, NS); SMTP vs IMAP roles; persistent connections benefit; cookie mechanics; why Zipf's law motivates caching/CDNs; BitTorrent tit-for-tat.

Steps: Common chapter workflow (A–G) with the batches above. 8 batches — same incremental-write discipline as Part 5.

---

## Part 8: Capítulo 8 — Segurança de Redes

**File:** Create `chapters/cap8.html` · **PDF pages:** 787–900 (book 763–876)
**Read batches (6):** `787-806`, `807-826`, `827-846`, `847-866`, `867-886`, `887-900`

**Sections to cover:** 8.1 Cryptography (princípio de Kerckhoff, substituição, transposição, one-time pads) · 8.2 Symmetric-Key (DES*, AES, modos de cifra: ECB/CBC/CTR, criptoanálise*) · 8.3 Public-Key (RSA) · 8.4 Digital Signatures (chave simétrica, chave pública, message digests/SHA, birthday attack*) · 8.5 Management of Public Keys (certificados, X.509, PKI) · 8.6 Communication Security (IPsec, firewalls, VPNs, segurança 802.11) · 8.7 Authentication (desafio-resposta, Diffie-Hellman e MITM, KDC, Kerberos) · 8.8 Email Security (PGP, S/MIME) · 8.9 Web Security (DNS spoofing/DNSSEC, SSL/TLS, código móvel) · 8.10 Social Issues (privacidade, liberdade de expressão, direitos autorais — resumo curto) · 8.11 Summary.

**Treatment overrides (user syllabus):** **full** treatment for 8.8 (Email Security): PGP in detail (how the hybrid scheme combines RSA, IDEA/symmetric encryption and hashing; key rings; web of trust) and S/MIME. Remaining starred subsections: brief.

**Required widgets:**
1. **Cifra de César/substituição interativa** — text input + key slider; live ciphertext; a "frequência de letras" bar chart showing why substitution falls to frequency analysis.
2. **RSA com números pequenos** — user picks small primes p, q from a dropdown; widget computes n, φ(n), e, d, then encrypts/decrypts a small number showing the modular exponentiation. Educational scale only (explicit disclaimer no widget).
3. **Troca Diffie-Hellman passo a passo** — Alice/Bob columns computing g^x mod p with concrete small numbers; toggle "ataque MITM (Trudy)" showing why authentication is needed.
4. **Explorador do handshake TLS** — step-through: ClientHello → ServerHello+certificado → troca de chaves → dados cifrados, each step explained.

**Exercise themes:** Kerckhoff's principle; why one-time pads are perfect yet impractical; ECB weakness; RSA mini-computation; digital signature properties (autenticidade, integridade, não-repúdio); why DH alone falls to MITM; certificate chain validation; firewall vs IPsec scope.

Steps: Common chapter workflow (A–G) with the batches above.

---

## Final integration check (orchestrator, after Part 8)

- [ ] Run the verifier over all 8 files: `for f in chapters/cap*.html; do python3 scripts/verify_chapter.py "$f"; done` — expect 8× `OK`.
- [ ] Check all index links and prev/next chapter links resolve (`grep -o 'href="[^"]*"' chapters/*.html index.html` and confirm each target exists).
- [ ] Open `index.html` in a browser, click through every chapter, exercise one quiz and one widget per chapter.
- [ ] Commit any link fixes: `fix(nav): corrige links entre capítulos`.
