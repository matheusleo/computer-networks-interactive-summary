# Revisão — Capítulo 7: A Camada de Aplicação

> Plano de revisão para `chapters/cap7.html` (branch `review/summary`). Capítulo gerado por modelo **mais fraco** que os caps. 1–5 → escrutínio extra. **Refatoração de prosa/widget é permitida** (itens marcados REFACTOR com justificativa); **sem deletar seções inteiras**.

## Contexto e restrições

- Total atual de exercícios (`data-quiz` + `data-reveal`): **10** (7 `data-quiz` + 3 `data-reveal`) → restam **2 slots** (teto = 12). Workstream B só pode **acrescentar** exercícios (append).
- Toda prosa em **pt-BR**. Usar somente o design system existente (`assets/styles.css`, `assets/widgets.js` e os estilos inline já presentes no `<head>`). Contrato de quiz/reveal confirmado em `assets/widgets.js` (`data-quiz` + `.options button[data-correct]` + `.explanation`; `data-reveal` + `.reveal-btn` + `.answer`).
- **Dois workstreams paralelos, mesmo arquivo, sem conflito:**
  - **Workstream A — Conteúdo:** edita apenas a *prosa expositiva* (`<p>`, `<ul>`, `<ol>`, `<table>` de conteúdo, `<h3>`) que vem **antes** do `<div class="widget">` / `<p class="source-ref">` de cada seção. Nunca toca markup de widget, `<script>`, `<style>`, nem a seção `exercises`.
  - **Workstream B — Widgets & Exercícios:** edita apenas o markup dentro de `<div class="widget">`, os `<script>` no fim do `<body>`, o `<style>` no `<head>`, e a seção `<section class="exercises">` (somente *append*). Nunca toca a prosa expositiva.
- Fronteira de território nítida: A = parágrafos/tabelas **antes** de cada `<div class="widget">` ou `source-ref`; B = de `<div class="widget">` em diante + `<style>`/`<script>` + `exercises`. As tabelas DNS (§7.1.2) e de versões HTTP (§7.3) precisam de atenção: a **tabela de tipos de registro DNS** é prosa expositiva → **território A**; a **tabela HTTP/1.0-1.1-2** está *dentro* de `id="httpWidget"` → **território B**.

---

## Achados de acurácia (verificados contra o PDF)

Páginas do livro = páginas do PDF − 24. Lotes lidos (4, sendo o 4º focado em distribuição de conteúdo onde o modelo fraco mais erra): PDF 635–654 (§7.1 DNS), 631–650 (§7.2 cabeçalho/MIME início), 655–672 (§7.2 SMTP/IMAP/POP3/webmail + §7.3 início), 758–777 (§7.5 Zipf/proxies/CDN/BitTorrent).

As 6 afirmações mais carga-pesada verificadas:

1. **Cadeia de resolução DNS e tipos de registro** — ⚠ **IMPRECISÃO (prioridade alta).** A cadeia recursiva/iterativa, 13 raízes (`a`–`m.root-servers.net`), anycast, TTL, cache não-autoritativo: tudo **correto** (livro p.620–622). MAS a **tabela de tipos de registro** (§7.1.2) lista 9 tipos e **omite SRV**, que está na Fig. 7-3 do livro (p.617): SOA, A, AAAA, MX, NS, CNAME, PTR, SPF, **SRV**, TXT (10 tipos). SRV é citado no livro como "host that provides a service" e generaliza o MX. Adicionar a linha SRV.

2. **Diálogo SMTP / comandos** — ✓ **correto.** O exemplo do cap. (HELO/MAIL FROM/RCPT TO/DATA/`.`/QUIT com códigos 220/250/354/221) bate com a Fig. 7-15 (p.640). Porta 25 (transfer) vs 587 (submission com AUTH para evitar *open mail relay*), EHLO/ESMTP e as extensões (AUTH, BINARYMIME, CHUNKING, SIZE, STARTTLS, UTF8SMTP) batem com a Fig. 7-16 (p.641) e p.642. MX consultado por DNS — correto. **Sem erro.**

3. **Métodos/códigos HTTP e conexões persistentes** — ✓ **correto.** GET/POST/HEAD, 1xx–5xx, 200/301/404/403/500, keep-alive, pipelining, HPACK, HTTP/3 sobre QUIC: todos coerentes. A justificativa de conexões persistentes (RTT do handshake + slow-start amortizados) está certa. **Sem erro de fato.** (Ver A-4 para refinamento de "negociação de conteúdo" no HTTP/1.1.)

4. **Mecânica de cookies** — ⚠ **não re-verificado no PDF nesta passagem** (orçamento de 4 lotes consumido em DNS/email/conteúdo). Os fatos do cap. (RFC 2109, Netscape 1994, 5 campos Domain/Path/Content/Expires/Secure, ≤4 KB, pixel 1×1 de terceiros, *third-party cookies*, spyware) correspondem ao tratamento clássico do Tanenbaum §7.3.2 e são de **alta confiança**, mas marcar para conferência rápida contra PDF p.663 antes do merge. Sem ação obrigatória se a checagem confirmar.

5. **Lei de Zipf e raciocínio de CDN/cache** — ✓ **correto.** Fórmula `C = 1/(1 + 1/2 + … + 1/N)` e "k-ésimo mais popular ≈ C/k" batem **exatamente** com p.737. A redação do cap. ("o item mais popular é duas vezes mais acessado que o segundo, três vezes mais que o terceiro") é a leitura correta de C/k. Power law / reta em log-log / longa cauda: correto (p.737–738). Redirecionamento DNS de CDN, dois níveis do Akamai (1998), TTLs curtos, geolocalização pelo IP do resolver, exemplo fluffyvideo: tudo bate (p.744–748). **Sem erro.**

6. **BitTorrent tit-for-tat** — ⚠ **DUAS IMPRECISÕES (prioridade média/alta).**
   - **(a) Tamanho da peça (média).** Cap. (§7.5.4, item 1) diz peça "tipicamente **256 KB**". Livro p.751: "Different chunk sizes... **typically 64 KB to 512 KB**". Trocar "256 KB" por "tipicamente 64 KB a 512 KB". O hash "SHA1 / 160-bit" está **correto** (p.751).
   - **(b) Critério do tit-for-tat (alta).** Cap. (item 5) diz "cada peer prioriza enviar dados a **quem lhe enviou mais recentemente**". O livro (p.752) é claro: o peer recompensa **quem fornece as maiores taxas de download a ele** ("retrieving chunks from them while it uploads chunks to them... peers that provide the highest download performance"), não "mais recentemente". Corrigir para "prioriza enviar a quem lhe envia (faz upload) às **maiores taxas**". Além disso, o livro **hedga** explicitamente: o tit-for-tat "does not prevent clients from gaming the system" (Piatek et al., 2007) — o cap. apresenta como equilíbrio estável sem ressalva. Adicionar a ressalva (curta).

Achados adicionais relevantes:

- **7.2 Correio Eletrônico — cobertura expandida ATENDIDA (✓).** O syllabus exige tratamento expandido: split UA/MTA, formato/MIME, diálogo SMTP, submission vs entrega final, IMAP vs POP3. O cap. cobre **todos** (§7.2.1–7.2.5 + webmail). **Sem expansão obrigatória.** Pequena imprecisão: a lista de tipos MIME (§7.2.3) lista 7 tipos e **omite `model`** (3D), que está na Fig. 7-13 (p.635: text, image, audio, video, **model**, application, message, multipart). Acréscimo opcional (prioridade baixa).

- **7.4 Streaming — fiel mas FINO vs livro (prioridade média).** §7.4 é a maior seção do capítulo no livro (p.697–733, ~37 páginas) e o syllabus marca só "ao vivo" como *brief*. O cap. cobre áudio/vídeo digital, DASH, RTP/RTCP/RTSP, VoIP e playout buffer corretamente, mas de forma comprimida. Lacuna factual menor: o cap. atribui MP3 a "MPEG Audio Layer 3" (correto) mas não distingue claramente que **RTSP é controle e não transporta mídia** — já está ok no texto. Expansão **opcional** (não obrigatória pelo syllabus): uma frase sobre **interleaving/FEC** para recuperação de perdas em VoIP, e sobre o trade-off do tamanho do buffer de playout (latência vs. proteção contra jitter). Baixa prioridade.

- **7.5 Distribuição de conteúdo — fiel, expansão opcional (prioridade baixa).** Server farm, front-end/middlebox, proxy upstream/downstream, benefício marginal acima de ~100 usuários (p.742 confirma "about... 100 people"): tudo correto. Falta o conceito de **flash crowd** (p.747, exemplo da eleição Bush×Gore 2000) — bom acréscimo de prosa, mostra por que CDN escala sob surto. DHTs/Kademlia/roteamento por chave: correto, mas o cap. diz "roteamento XOR" — Kademlia usa **métrica de distância XOR**, redação aceitável.

- **Erro factual pontual (prioridade alta, A):** §7.3.1 afirma que o navegador "abre conexão TCP na porta **80**" como passo fixo. Correto para HTTP, mas o widget e o texto moderno deveriam mencionar 443/HTTPS como o caso usual hoje. O `msgs[6]` do widget DNS já diz "porta 80 (ou 443)". Alinhar a prosa (mencionar 443).

---

## Hand-trace dos widgets (corretude algorítmica)

### Widget DNS (`id="dnsWidget"`, script ~linhas 480–540)
- 7 nós `dn0`–`dn6`; `msgs[]` com 7 entradas; `reset()` → `step=-1`. `dnsNext`: avança um passo, desativa anterior, ativa atual; nota iterativa aparece nos passos 1–4; em `step===6` → "Resolução concluída". Simulação de cache (`cacheCb.checked && step===-1`): ativa `dn0`, marca `dn1` como `cached`, mostra `dnsCacheNote`, `step=7`. **Lógica de passo/cache funciona, sem bug de runtime.**
- ⚠ **INCOERÊNCIA DE CONTEÚDO (prioridade alta, REFACTOR — território B, pois são as âncoras dentro do widget):** há um nível fantasma e mensagens contraditórias na cadeia:
  - Texto estático do nó `dn3` (linha 115): "Consultando servidor .br → retorna NS de **com.br**".
  - `msgs[3]` no script (linha 487): "Servidor do TLD .br retorna o endereço dos servidores autoritativos de **exemplo.com.br**." → **contradiz** o `dn3` estático.
  - `dn4` (linha 116) + `msgs[4]` (linha 488): "Servidor com.br delega para o NS autoritativo de exemplo.com.br" → cria um **passo redundante** (o `.br`/`com.br` aparece duas vezes).
  - **Justificativa do REFACTOR:** o registro de domínios `.br` é gerido pelo registro `.br` (Registro.br) e `com.br` é uma zona real, então um nível `.br → com.br → exemplo.com.br` é defensável — mas então o `dn3` deve dizer "retorna NS de **com.br**" e o `msgs[3]` precisa **concordar** ("retorna NS de com.br", não "exemplo.com.br"). Hoje o estático e o script divergem. **Ação:** alinhar `msgs[3]` ao texto estático de `dn3` (parar em `com.br`), deixando `dn4`/`msgs[4]` como a delegação `com.br → exemplo.com.br`. Resultado: cadeia coerente raiz → `.br` → `com.br` → autoritativo, sem contradição estático×script.

### Widget HTTP (`id="httpWidget"`, script ~linhas 543–577)
- `httpExplain(el,key)`: limpa `.selected`, marca a linha, injeta `httpExplains[key]`. Todas as `key` dos `onclick` têm entrada no dicionário (`req-line, host, ua, accept, accept-enc, conn, cookie, status, date, ct, cl, ce, cache, set-cookie, body`). **Sem chave órfã.**
- `httpShowTab(tab)`: esconde os 3 painéis, mostra o escolhido, reseta a caixa de explicação. Mapa `{req:'Req',resp:'Resp',versions:'Versions'}` casa com os ids. **Funciona.**
- Tabela de versões: linha "Head-of-line blocking" → HTTP/2 "Sim (TCP), resolvido no HTTP/3" — **factualmente correto**. **Nenhum bug funcional.**
- **Nit (prioridade baixa, B):** o botão da aba 3 chama "HTTP/1.0 vs 1.1 vs 2", mas o spec pedia "tab comparando HTTP/1.0, 1.1 (conexões persistentes) e cookies". Cookies já aparecem nas abas Req (`Cookie:`) e Resp (`Set-Cookie:`). Aceitável; opcional renomear ou citar cookies na explicação da aba.

### Widget CDN (`id="cdnWidget"`, script ~linhas 580–700)
- `resize()` ajusta canvas; `draw(mode)` desenha grid de pontos, depois arcos. Modo `origin`: arcos cliente→origem com `latenciesOrigin`, origem grande. Modo `cdn`: arcos tracejados origem→nós CDN + arcos cliente→`cdnNodes[i]` com `latenciesCDN`, nós CDN desenhados. Tabela reconstruída por `tbody.innerHTML`. `cdnShow` alterna botões e redesenha. **Sem bug funcional; latências são ilustrativas (ok).**
- **Nit (prioridade baixa, B):** em modo `origin`, `drawNode(origin,...)` é chamado duas vezes (linhas ~663 e ~681) — desenho duplicado inofensivo. Pode-se remover a segunda chamada para limpeza, opcional.

---

## Workstream A — Conteúdo (prosa expositiva; território: parágrafos/tabelas antes de cada widget/source-ref)

| # | Prio | Âncora (string única) | O que fazer | Critério de aceitação |
|---|------|------------------------|-------------|------------------------|
| A-1 | **alta** | linha da tabela `<tr><td>SPF</td><td>Sender Policy Framework</td><td>Política de envio de e-mail</td></tr>` (§7.1.2) | Inserir, logo **antes** dessa linha SPF, uma linha SRV: `<tr><td>SRV</td><td>Serviço (Service)</td><td>Host que provê um serviço (generaliza MX)</td></tr>`. Ajustar a prosa seguinte que diz "Os principais tipos são" se necessário citar SRV em uma frase. | Tabela passa a listar os 10 tipos da Fig. 7-3 do livro, incluindo SRV; verify script verde. |
| A-2 | **alta** | `prioriza baixar as peças mais raras primeiro` **não** — usar: `cada peer prioriza enviar dados a quem lhe enviou mais recentemente` (linha 336, item Tit-for-tat) | Reescrever para: prioriza enviar a quem **faz upload a ele às maiores taxas** (não "mais recentemente"); acrescentar ressalva curta de que o mecanismo dificulta — mas não impede totalmente — o *gaming* (cf. Piatek et al., 2007). | Texto reflete p.752 do livro (recompensa por taxa de download recebida) e inclui a ressalva; sem alterar markup do widget. |
| A-3 | **média** | `hash SHA1 de cada <em>peça</em> do arquivo (tipicamente 256 KB)` (linha 332) | Trocar "tipicamente 256 KB" por "tipicamente de **64 KB a 512 KB**". Manter "hash SHA1 (160 bits)" — opcional acrescentar "(160 bits)". | Reflete intervalo da p.751; SHA1 mantido. |
| A-4 | **alta** | `abre conexão TCP na porta 80; (4) envia requisição HTTP` (passo da §7.3.1) | Ajustar para mencionar "porta 80 (ou **443 para HTTPS**, hoje o caso usual)". | Prosa coerente com o widget DNS (`msgs[6]`) e com a prática atual. |
| A-5 | baixa | `<em>multipart</em> (mixed, alternative, parallel, digest)` (lista de tipos MIME, §7.2.3) | Acrescentar o tipo **`model`** (dados 3D) à enumeração de tipos principais, para casar com a Fig. 7-13 (8 tipos). | Lista MIME passa a incluir `model`. |
| A-6 | baixa | parágrafo final da §7.5.3 que começa `Na prática, o dono do site (ex: <em>fluffyvideo.com</em>)` | Acrescentar 1–2 frases sobre **flash crowd** (surto súbito de demanda; ex. clássico do livro: site da Secretaria de Estado da Flórida na eleição Bush×Gore de 2000) e por que a CDN absorve o surto. | Conceito de flash crowd presente; cita o exemplo do livro (p.747) sem inventar números novos. |
| A-7 | baixa | parágrafo de VoIP/playout na §7.4.4 que começa `Para mascarar jitter no playout` | (Opcional) Acrescentar frase sobre o trade-off do tamanho do buffer (latência ↑ vs. proteção a jitter ↑) e mencionar FEC/interleaving como técnica de recuperação de perdas. | Se aplicado, texto fiel ao §7.4 do livro; sem widget novo. |

## Workstream B — Widgets & Exercícios (markup de widget, script, style, exercises append)

| # | Prio | Âncora (string única) | O que fazer | Critério de aceitação |
|---|------|------------------------|-------------|------------------------|
| B-1 | **alta** (REFACTOR) | no script DNS, `msgs[]`: `'Servidor do TLD .br retorna o endereço dos servidores autoritativos de <strong>exemplo.com.br</strong>.'` | Alinhar `msgs[3]` ao nó estático `dn3` ("retorna NS de **com.br**"), eliminando a contradição estático×script. Resultado coerente: raiz → `.br` (retorna NS de com.br) → `com.br` (retorna NS autoritativo de exemplo.com.br) → autoritativo (registro A). Justificativa: hoje o estático diz "com.br" e o script diz "exemplo.com.br" no **mesmo passo**. | Cadeia DNS sem contradição entre `dn3` (HTML) e `msgs[3]` (JS); widget continua a destacar 7 nós; verify verde. |
| B-2 | baixa | no script CDN, segunda chamada `drawNode(origin, mode==='origin' ? '#4fb3a9' : 'rgba(79,179,169,0.45)', R*1.3);` (linha ~681) | (Opcional, limpeza) Remover o desenho duplicado da origem em modo `origin` (já desenhada na linha ~663), ou consolidar. Não muda comportamento visível. | Origem desenhada uma vez por modo; sem regressão visual. |
| B-3 | baixa | botão da aba 3 do HTTP: `<button id="httpTabVersions" onclick="httpShowTab('versions')">HTTP/1.0 vs 1.1 vs 2</button>` e dicionário `httpExplains` | (Opcional) Citar cookies explicitamente: na explicação `'cookie'`/`'set-cookie'` reforçar o vínculo com estado de sessão (já parcialmente presente), atendendo ao spec "tab comparando ... e cookies". | Sem regressão; explicação de cookies clara. |
| B-4 | **média** | fim de `<section class="exercises">`, **após** o `<div class="quiz" data-quiz>` da questão 10 (anterior a `</section>`) | **Append** exercício 11 (multiple-choice) sobre **diálogo SMTP**: ex. "Qual comando SMTP o cliente usa para indicar o(s) destinatário(s), um por linha?" → resposta `RCPT TO`, distratores `MAIL FROM`, `DATA`, `HELO`. Usar o contrato `data-quiz` + `.options button[data-correct]` + `.explanation`. | 11º exercício (≤12); engine destaca correto/errado; cobre tema do syllabus "SMTP vs IMAP". |
| B-5 | **média** | fim de `<section class="exercises">`, após B-4 | **Append** exercício 12 (`data-reveal`) sobre **MIME / Content-Transfer-Encoding**: pedir para explicar quando usar **base64** vs **quoted-printable** e por que (texto quase-ASCII → quoted-printable mais compacto; binário → base64, expansão ~33%). Usar contrato `data-reveal` + `.reveal-btn` + `.answer`. | 12º exercício (atinge o teto de 12, **não ultrapassar**); resposta fiel à p.633–634 do livro. |

> **Atenção ao teto:** após B-4 e B-5 o total é **12** (`data-quiz`+`data-reveal`). Nenhum exercício adicional além desses dois pode ser criado. Se for preferível cobrir outro tema (ex.: tipos de registro DNS A/MX/CNAME/NS), substituir um dos dois — **não somar**.

---

## Resumo de contagem
- **Workstream A (Conteúdo):** 7 itens — 3 alta (A-1 SRV, A-2 tit-for-tat, A-4 porta 443), 1 média (A-3 tamanho de peça), 3 baixa (A-5 MIME model, A-6 flash crowd, A-7 VoIP buffer/FEC).
- **Workstream B (Widgets & Exercícios):** 5 itens — 1 alta REFACTOR (B-1 cadeia DNS), 2 média (B-4 e B-5, novos exercícios append → total 12), 2 baixa (B-2 CDN limpeza, B-3 HTTP cookies).
- **Exercícios:** 10 atuais → +2 (B-4, B-5) = **12** (no teto, não ultrapassar).
- **Acurácia:** 1 erro factual de conteúdo (A-2 tit-for-tat "mais recentemente" → "maiores taxas") + 1 omissão de tabela (A-1 SRV) + 1 incoerência de widget (B-1 cadeia DNS estático×script) são as correções de **prioridade alta**. Demais são imprecisões menores ou expansões opcionais. Cookies (achado 4) pendente de conferência rápida no PDF antes do merge.
