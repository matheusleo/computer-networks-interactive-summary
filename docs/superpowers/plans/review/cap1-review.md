# Revisão do Capítulo 1 — Introdução (`chapters/cap1.html`)

> **Objetivo:** melhorias *aditivas* ao resumo interativo do Cap. 1. **Não remover nem refatorar**
> conteúdo existente. Toda prosa em pt-BR. Manter o design system (sem novos arquivos CSS; estilos
> inline de widget mínimos, reaproveitando variáveis de `assets/styles.css`).

## Estado atual (linha de base, verificado)

- **Seções de conteúdo:** 9 (`content-section` para §1.1–1.7 + uma seção combinada "1.8 e 1.9").
- **Widgets não-quiz:** 2 — *Explorador de camadas OSI vs TCP/IP* (`data-tabs`, ~linha 116) e
  *Comutação de circuitos vs pacotes* (`data-mode`, ~linha 156). Scripts inline ~linhas 340–429.
- **Exercícios:** **10** (6 `data-quiz` múltipla escolha + 4 `data-reveal` dissertativas), ~linhas 231–319.
- **Limite do verificador:** `5 <= count(data-quiz|data-reveal) <= 12`. **Folga = exatamente 2 novos exercícios.**
- Cobertura é, no geral, sólida e fiel ao livro. As lacunas abaixo são pontuais (subtópicos rasos),
  não seções faltantes.

## Regra de não-conflito entre os dois workstreams (CRÍTICO)

Os dois agentes editam o **mesmo arquivo em paralelo**. Para nunca tocarem as mesmas linhas:

- **Workstream A (Conteúdo)** edita **apenas dentro dos `<p>` de prosa** das `content-section`
  (§1.1–1.7), inserindo `<p>` novos *imediatamente após* a âncora citada. **A nunca toca:**
  blocos `<div class="widget">`, a `<section class="exercises">`, a `<section class="bibliography">`,
  nem o `<script>` inline (linhas ~340–429).
- **Workstream B (Widgets & Exercícios)** edita **apenas:** (1) o bloco `<style>` no `<head>`
  (append antes de `</style>`), (2) insere widgets ancorados em `<p class="source-ref">` específicos
  (ponto de inserção *após* a source-ref — fora da prosa que A altera), (3) a `<section class="exercises">`,
  e (4) o `<script>` inline (append de novas IIFEs antes do `</script>` da linha ~429). **B nunca toca**
  os `<p>` de prosa interna das seções.
- Âncoras `source-ref` são pontos de fronteira: A insere *antes* delas (no corpo da prosa), B insere
  *depois* delas (início do próximo bloco). Não há sobreposição.

---

## Workstream A — Conteúdo (somente prosa, pt-BR)

> Cada item: inserir um `<p>` novo logo após a âncora (uma frase/heading único já existente). Nunca
> reescrever o parágrafo âncora. Nunca tocar widgets/exercícios/script.

### A1 — §1.2: distinguir "rede vs internet" com a hierarquia de ISPs ausente — **baixa**
- **Âncora:** `<h3>1.2.5 Inter-redes (internetworks)</h3>` (a prosa após ela termina em
  "…comuta pacotes nessa camada.").
- **O quê:** acrescentar 1 `<p>` curto reforçando que uma *internet* (minúsculo) é o conceito genérico
  e a *Internet* é uma instância específica, e que a cola entre redes heterogêneas é o protocolo da
  camada de rede (preparando o gancho com §1.4). Não duplicar o que já está dito sobre gateway/roteador.
- **Aceitação:** novo `<p>` presente após o §1.2.5; sem alterar o `<p>` âncora; verificador continua verde.

### A2 — §1.3.2: tornar concreto o argumento fim-a-fim e a multiplexação estatística — **média**
- **Âncora:** `<h3>1.3.2 Questões de projeto das camadas</h3>` (parágrafo único e denso que lista as questões).
- **O quê:** adicionar 1 `<p>` que exemplifique **roteamento** com o caso do livro (London→Rome
  via Paris quando o enlace da Alemanha cai, p. 34) e a **multiplexação estatística** (compartilhar
  banda conforme a demanda de curto prazo, não fração fixa, p. 34). Isso ancora abstrações que hoje só
  aparecem como lista.
- **Aceitação:** `<p>` novo cita o exemplo de rerroteamento e a definição de multiplexação estatística;
  parágrafo âncora intacto.

### A3 — §1.3.3: explicitar store-and-forward × cut-through e a tabela dos 6 serviços — **média**
- **Âncora:** `<h3>1.3.3 Serviço orientado a conexão vs. não orientado a conexão</h3>`.
- **O quê:** o parágrafo atual já menciona os seis tipos, mas em texto corrido. Adicionar 1 `<p>` que
  reforce o porquê de serviços não confiáveis coexistirem com confiáveis (Ethernet não garante entrega;
  tempo real prefere perder pacote a esperar ACK — p. 36–37), conectando explicitamente com TCP/UDP do
  Cap. 6. (O conteúdo dá base ao novo exercício B-EX2, mas é prosa independente.)
- **Aceitação:** `<p>` novo presente; cita Ethernet best-effort e o trade-off de tempo real.

### A4 — §1.5.1: detalhar a "última milha" e camadas de ISP (peering/trânsito/Tier 1) — **baixa**
- **Âncora:** o `<p>` que começa com `A arquitetura atual: um computador doméstico conecta-se a um`
  (segundo parágrafo de §1.5.1, termina em "…colocation nos POPs.").
- **O quê:** adicionar 1 `<p>` curto consolidando a hierarquia ISP (acesso → POP → backbone → IXP →
  Tier 1) como uma cadeia, deixando explícita a diferença entre **peering** (troca direta gratuita) e
  **trânsito** (pago). O parágrafo atual lista os termos mas não os encadeia.
- **Aceitação:** `<p>` novo encadeia a hierarquia e define peering × trânsito sem repetir literalmente
  o parágrafo âncora.

### A5 — §1.7: regra mnemônica B vs b e KB vs kbps — **baixa**
- **Âncora:** o `<p>` que começa com `Há uma armadilha crucial entre` (§1.7, termina em
  "…não potências de dois.").
- **O quê:** adicionar 1 `<p>` muito curto com uma regra prática/mnemônica (taxas = base 10, minúsculo
  "b"; armazenamento = base 2, maiúsculo "B") e um exemplo numérico de conversão (ex.: "baixar um arquivo
  de 1 GB por uma linha de 1 Gbps demora ~8 s, não 1 s"). Reforça o exercício 5 existente sem alterá-lo.
- **Aceitação:** `<p>` novo com a mnemônica e o exemplo dos ~8 s; §1.7 source-ref intacta.

---

## Workstream B — Widgets & Exercícios

> B edita: `<style>` no head, pontos *após* `source-ref` selecionadas, `<section class="exercises">`,
> e o `<script>` inline. **Teto de exercícios = 12; hoje há 10 → adicionar no máximo 2.**

### Melhorias em widgets existentes

#### B1 — Explorador de camadas: marcar o mapeamento OSI↔TCP/IP — **média**
- **Âncora:** o array `tcpip` dentro da IIFE do Widget 1 (`<script>`, ~linhas 352–357), e o objeto
  `osi` (~linhas 343–351). Edição **somente no script** + opcional 1 linha no `<style>`.
- **O quê:** adicionar a cada camada TCP/IP um campo indicando a(s) camada(s) OSI equivalente(s)
  (ex.: TCP/IP "Aplicação" → OSI 5+6+7; "Link" → OSI 1+2) e exibi-lo no painel de detalhe. Hoje os dois
  stacks são independentes e o aluno não vê o mapeamento, que é o ponto pedagógico central de §1.4.4.
- **Aceitação:** clicar numa camada TCP/IP mostra "Equivale às camadas OSI: …"; clicar numa OSI mostra
  a contraparte TCP/IP; nenhuma alteração na prosa de §1.4.

#### B2 — Comutação circuitos vs pacotes: simular falha de enlace — **alta**
- **Âncora:** a IIFE do Widget 2 (`<script>`, ~linhas 381–428) e o markup do widget
  (`<div class="widget">` ~linha 156, especificamente o `<div class="tab-buttons" id="switch-mode">`).
- **O quê:** adicionar um botão "Quebrar enlace B–C" (terceiro controle, não um terceiro modo). Com o
  enlace quebrado: no modo **circuito**, a animação para e o status mostra "circuito caiu — chamada
  derrubada"; no modo **pacotes**, o status mostra o pacote desviando (mensagem de rerroteamento) —
  ilustrando a robustez. Isso transforma o widget de "animação linear" em demonstração do trade-off
  central (suporta o exercício 6 existente). Reset limpa o estado de falha.
- **Aceitação:** com enlace quebrado, circuito reporta queda e pacote reporta desvio; sem quebra, o
  comportamento atual é idêntico ao de hoje; `busy` continua impedindo cliques concorrentes.

### Novos widgets

#### B3 — Encapsulamento de cabeçalhos (Figura 1-15) — **alta**
- **Conceito ensinado:** como uma mensagem ganha um header em cada descida de camada e os perde na
  subida (a "comunicação real" de §1.3.1, Fig. 1-15 do livro, p. 33). É a lacuna interativa mais
  evidente: a prosa descreve, mas não há widget.
- **Âncora de inserção:** **após** `<p class="source-ref">Fonte: …§1.3 (pp. 29–41)</p>` (~linha 101),
  antes do fechamento `</section>` de §1.3. (A não toca esse ponto — só edita os `<p>` acima.)
- **Contrato de markup:** `<div class="widget">` com um botão "Descer a pilha ▼ / Subir ▼" e uma área
  que renderiza, passo a passo, a unidade de dados crescendo (`M` → `[H4|M]` → `[H3|H4|M]` …) e depois
  encolhendo no lado receptor. Estado e animação numa **nova IIFE** appendada no `<script>` inline
  (antes de `</script>` ~linha 429). Sem canvas; caixas com as classes/variáveis existentes. Acrescentar
  ao `<style>` no head só o necessário (ex.: `.encap-pdu { display:flex; gap:2px }`).
- **Aceitação:** clicar avança 1 camada por vez mostrando o header adicionado/removido com rótulo
  (`H4`, `H3`, `H2`/trailer `T2`); reinicia ao chegar ao topo; não conflita com os IDs dos widgets 1 e 2.

#### B4 — (NÃO adicionar um 3º widget novo se estourar o orçamento de tempo) — **baixa**
- B3 é o widget novo prioritário. Um eventual segundo widget novo (ex.: classificador
  PAN/LAN/MAN/WAN por slider de distância) fica como *opcional baixa* e **não deve** ser feito se
  competir com a qualidade de B3. Não há restrição do verificador sobre nº de widgets além de `>= 2`.

### Novos exercícios (máx. 2 — respeitar teto 12)

> Inserir **dentro de `<section class="exercises">`**, após o exercício 10 (`</div>` ~linha 319),
> antes do `</section>` ~linha 321. Numerar como 11 e 12.

#### B-EX1 — (múltipla escolha) serviço × protocolo / interface — **média**
- **Conceito:** §1.3.5 / §1.4.4 — testar a distinção serviço (interface, "o quê") vs protocolo
  ("como", entre peers). Hoje há a dissertativa 7 sobre isso, mas nenhuma de múltipla escolha que force
  a discriminação fina (incluir distrator que troca os dois).
- **Contrato:** `data-quiz` com 4 opções, `data-correct` na que associa serviço→interface e
  protocolo→formato dos pacotes; `<div class="explanation">` citando o paralelo com ADT/OOP.
- **Aceitação:** exercício 11 renderiza, engine marca correto/errado; total de exercícios = 11.

#### B-EX2 — (dissertativa, `data-reveal`) circuito × pacote no núcleo 3G — **média**
- **Conceito:** §1.5.2 — por que o núcleo UMTS tem equipamento *tanto de circuito (MSC/voz/PSTN)
  quanto de pacote (SGSN/GGSN/dados)*. Amarra §1.3.3 (orientado a conexão × datagrama) ao exemplo real
  de §1.5.2; nenhum exercício atual cobre essa síntese.
- **Contrato:** `data-reveal` com `<button class="reveal-btn">Mostrar resposta</button>` e
  `<div class="answer">` explicando a transição circuito→pacote e por que voz favorece circuito (QoS/
  reserva) e dados favorecem pacote (robustez/eficiência estatística).
- **Aceitação:** exercício 12 com reveal funcional; total = **12** (teto exato); verificador verde.

---

## Checklist de verificação final (cada agente, antes do commit)

- [ ] `python3 scripts/verify_chapter.py chapters/cap1.html` → `OK — all checks passed`.
- [ ] Contagem de exercícios **≤ 12** (B confirma 12 exatos se ambos B-EX forem adicionados).
- [ ] Nenhum conteúdo existente removido; `git diff` mostra apenas inserções.
- [ ] A e B não editaram as mesmas linhas (rebase/merge limpo).
- [ ] Abrir `chapters/cap1.html` no navegador e exercitar B2 (quebrar enlace) e B3 (encapsulamento),
      ou declarar explicitamente "UI não verificada em navegador".
