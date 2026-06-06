# Revisão — Capítulo 8 (Segurança de Redes)

Arquivo: `chapters/cap8.html`. Branch: `review/summary`. Engine: `assets/widgets.js`; estilos: `assets/styles.css`.

> **Atenção (gerado por modelo mais fraco):** este capítulo foi auditado com rigor extra. As verificações abaixo são contra Tanenbaum & Wetherall, 5ª ed. (PDF; página do livro = página do PDF − 24).

## Estado atual
- Verificador (`python3 scripts/verify_chapter.py chapters/cap8.html`): **OK — all checks passed**.
- Contagem de exercícios: **7 `data-quiz` + 3 `data-reveal` = 10** (orçamento ≤ 12 → folga de 2). Pode-se **adicionar até 2** novos exercícios.
- Widgets: Cifra de César, RSA, Diffie-Hellman, Handshake TLS. Todos presentes conforme spec.

---

## Achados de acurácia (verificados contra o PDF)

Batches lidos (≤ 3 batches, ≤ 20 pp): RSA/chave-pública (PDF 818–820), simétrica/AES/DES (PDF 802–803, 808–810), PGP/e-mail (PDF 865–868), handshake TLS (PDF 878–880), autenticação (PDF 851–852). Diffie-Hellman verificado por hand-trace numérico (ver abaixo).

| # | Claim | Veredito |
|---|-------|----------|
| 1 | **RSA — n/φ/e/d e exemplo** (§8.3.1). Passos: n=p·q, z=(p−1)(q−1), escolher d coprimo de z, achar e com e·d≡1 mod z; C=Pᵉ mod n; P=Cᵈ mod n. | **CORRETO.** Bate com o livro (Fig. 8-17, exemplo p=3,q=11,n=33,z=20,d=7,e=3). HTML usa φ(n) onde o livro escreve z — equivalente. **Pequena inconsistência (baixa):** a lista ordenada do §8.3.1 segue o livro ("escolha d, depois e"), mas o JS do widget faz o inverso (escolhe e=65537/pequeno, calcula d). Ambos válidos; ver Workstream A item A4. |
| 2 | **Diffie-Hellman aritmética + MITM** (§8.7.2). "n=47, g=3: Alice x=8 envia 28; Bob y=10 envia 17; chave 4." | **CORRETO.** Hand-trace: 3⁸ mod 47=28, 3¹⁰ mod 47=17, 28¹⁰ mod 47=17⁸ mod 47=**4**. Exemplo canônico de Tanenbaum. Todas as 9 combinações de p∈{47,23,53}×g∈{3,5,7} produzem chave consistente A=B (ver Workstream B). |
| 3 | **AES/DES tamanhos** (§8.2.1–2). DES: bloco 64, chave 56, 16 rodadas. AES: bloco 128, chaves 128/192/256, 10/12/14 rodadas, 4 transformações, GF, MixColumns omitida na última rodada. | **CORRETO.** Bate com livro pp. 784–786 (`if (r < ROUNDS) mix_columns`). 3DES EDE 112 bits efetivos — correto. |
| 4 | **Assinatura digital + message digest** (§8.4.3). Protocolo P + D_A(MD(P)); Bob recomputa MD(P) e verifica com E_A. | **CORRETO.** Bate com o livro. SHA-1 160 bits/blocos 512, SHA-2, MD5 128 quebrado — corretos. |
| 5 | **PGP — esquema híbrido** (§8.8.1). | **ERRO DE ORDEM (alta).** O HTML lista a compressão como **passo 1 (antes de assinar)** e a assinatura como passo 5. O livro (Fig. 8-44) faz o **inverso**: (1) MD5(P) e assina o hash com D_A; (2) concatena P+hash assinado → P1; (3) **só então** comprime P1 com ZIP → P1.Z; (4) gera chave IDEA única K_M; (5) cifra P1.Z com IDEA; (6) cifra K_M com E_B; (7) Base64. Componentes (IDEA 128, RSA p/ K_M, MD5) estão certos, mas a **sequência precisa ser corrigida**. Ver A1. |
| 6 | **Handshake TLS** (§8.9.3). 8 passos no widget; prose lista 8 itens. | **CORRETO (com nota).** O livro (Fig. 8-50) tem **9 mensagens**: ChangeCipher e Finished são mensagens separadas em cada lado (6+7 cliente, 8+9 servidor). O HTML/widget funde ChangeCipher+Finished num passo por lado — compressão pedagógica aceitável, conteúdo correto. Premaster 384 bits ✓, derivação premaster+nonces ✓, RC4-128+MD5 / 3DES+SHA-1 ✓, RFC 5246 ✓, fragmentos 16 KB, fluxo compressão→MAC→cifragem ✓. Ver A5 (nota opcional sobre 9 mensagens). |

**Hand-trace dos widgets (JS):**
- **RSA** (`rsaCompute`, `modpow`, `modInverse`): padrão p=11,q=13,M=42 → n=143, φ=120, e=7, d=103, C=81, P=42 ✓ round-trip. Caso de borda p=3,q=5 (φ=8) → e=3,d=3,C=4,P=4 ✓. `modInverse` (Euclides estendido) e `modpow` (BigInt) corretos. **Sem bugs.**
- **Diffie-Hellman** (`buildDhSteps`, `buildDhMitmSteps`): aritmética correta em todas as combinações. **Sem bug aritmético.** Dois defeitos não-aritméticos (ver B1, B2).
- **Caesar** (`caesarEncrypt`, `buildFreqChart`): correto; o gráfico mostra a distribuição deslocada (demonstra a fraqueza monoalfabética). **Sem bugs.**
- **TLS** (`tlsData`, `tlsNext`): conteúdo correto; ver nota B (sem bug funcional).

---

## Lacunas vs. livro (expansão)

- **§8.8 (E-mail) — requisito FULL do syllabus.** Cobre PGP híbrido, keyrings, web of trust e S/MIME, mas: a **ordem do esquema híbrido está errada** (achado 5 → A1) e o tratamento de **keyrings** é raso (uma frase). O livro detalha dois keyrings (chaves privadas próprias + chaves públicas de contatos com campos de confiança). Expandir levemente (A2). S/MIME (§8.8.2) adequado para tratamento "breve".
- **§8.6 (IPsec/firewalls/802.11):** adequado. IPsec (AH/ESP/SA/IKE/modos), firewalls (stateful, app-gateway, DMZ, limitações), VPN, WEP→WPA2/802.11i — todos presentes e corretos. Sem expansão obrigatória.
- **§8.9 (DNSSEC/SSL):** DNSSEC (RRSets, KEY/SIG, cadeia de confiança, chaves offline) e SSL/TLS adequados. Sem expansão obrigatória. Pequeno typo "inundant" (A3).

---

# WORKSTREAM A — Conteúdo (prose)

> Território: **prosa expositiva** dentro de cada `<section>`, ANTES dos widgets/`source-ref`. Não toca markup de widget, scripts `<script>`, estilos `<style>`, nem a seção `exercises`.

### A1 — [ALTA] Corrigir a ordem do esquema híbrido do PGP — **REFACTOR**
- **Âncora (única):** `<li>Comprime M para reduzir o tamanho e aumentar a entropia.</li>`
- **O quê:** reescrever a lista ordenada inteira (`<ol>` de §8.8.1) para refletir a Fig. 8-44 do livro: (1) calcular MD5(M) e assinar o hash com a chave privada RSA do remetente (D_A); (2) concatenar M + hash assinado num bloco P1; (3) comprimir P1 com ZIP → P1.Z; (4) gerar chave IDEA de uso único K_M; (5) cifrar P1.Z com IDEA usando K_M; (6) cifrar K_M com a chave pública RSA do destinatário (E_B); (7) converter para Base64 para trânsito em e-mail. Ajustar o parágrafo seguinte ("O destinatário inverte…") para espelhar a nova ordem (Base64⁻¹ → decifra K_M com RSA privada → decifra P1.Z com IDEA → descomprime → separa M do hash → verifica hash com RSA pública do remetente).
- **Justificativa REFACTOR:** a sequência atual é factualmente incorreta (compressão antes de assinar; assinatura aplicada a M em vez de a P1). Não é só fraseado — inverte a lógica de segurança do PGP.
- **Critério de aceitação:** a ordem dos passos bate com Fig. 8-44 (assinar → concatenar → comprimir → IDEA → RSA(K_M) → Base64); `verify_chapter.py` continua OK; prosa em pt-BR.

### A2 — [MÉDIA] Aprofundar keyrings do PGP (requisito FULL)
- **Âncora (única):** `Cada usuário mantém dois <strong>keyrings</strong>: um com seus próprios pares de chaves e outro com as chaves públicas de contatos, cada uma com um nível de confiança atribuído manualmente.`
- **O quê:** expandir para 2–3 frases explicando os dois keyrings nomeados (private key ring e public key ring), que cada entrada no public key ring carrega campos de confiança ("key legitimacy" / "owner trust") e como a confiança transitiva da web of trust se apoia nesses campos. Manter dentro de §8.8.1, antes do `source-ref`.
- **Critério de aceitação:** distinção explícita private vs. public key ring + papel dos níveis de confiança; pt-BR; sem novos widgets.

### A3 — [BAIXA] Corrigir typo
- **Âncora (única):** `ataques DDoS que inundant servidores`
- **O quê:** "inundant" → "inundam".
- **Critério de aceitação:** sem erro ortográfico; nada mais alterado.

### A4 — [BAIXA] Alinhar a narrativa de geração de chaves RSA com o widget
- **Âncora (única):** `<li>Escolha d tal que d e z sejam coprimos (mdc(d, z) = 1).</li>`
- **O quê:** adicionar uma frase curta no parágrafo após o `<ol>` (não mudar a lista, que segue o livro) observando que, na prática (e no widget abaixo), costuma-se fixar primeiro o expoente público e (ex.: 65537 ou um pequeno coprimo de z) e então computar d = e⁻¹ mod z — ambas as ordens produzem o mesmo par válido. Evita que o leitor estranhe a divergência ordem-do-livro vs. ordem-do-widget.
- **Critério de aceitação:** frase presente; lista ordenada intacta; pt-BR.

### A5 — [BAIXA] Nota sobre as 9 mensagens do handshake TLS
- **Âncora (única):** `Bob confirma com ChangeCipher + Finished.`
- **O quê:** acrescentar frase curta após o `<ol>` esclarecendo que ChangeCipherSpec e Finished são, no protocolo real (Fig. 8-50), mensagens separadas em cada lado — totalizando 9 mensagens — aqui agrupadas por clareza.
- **Critério de aceitação:** nota presente; consistente com o widget (que também agrupa); pt-BR.

---

# WORKSTREAM B — Widgets & Exercícios

> Território: blocos `<style>` no `<head>`, markup dos widgets (`div.widget`), os `<script>` ao fim do `<body>`, e a seção `exercises` (**apenas append** de novos exercícios; não editar enunciados existentes). Não toca prosa expositiva.

### B1 — [MÉDIA] Corrigir escopo CSS do destaque no box MITM do Diffie-Hellman
- **Âncora (única):** `.dh-step .highlight { color: var(--accent-2); font-weight: bold; }`
- **O quê:** o `<span class="highlight">` injetado por `buildDhMitmSteps()` fica em `#dh-trudy-steps` (dentro de `.dh-mitm`), **não** dentro de `.dh-step` — logo o seletor descendente não casa e as chaves Alice-Trudy/Bob-Trudy renderizam sem destaque. Adicionar `.dh-mitm .highlight` ao seletor (ou trocar para uma regra global `.highlight`).
- **Critério de aceitação:** os valores de chave no box MITM aparecem destacados (cor `--accent-2`, negrito); César/RSA/TLS inalterados.

### B2 — [MÉDIA] Diffie-Hellman não reprocessa ao trocar p/g durante a animação
- **Âncora (única):** `document.getElementById('dh-mitm').addEventListener('change', function() {`
- **O quê:** não há listener de `change` nos selects `#dh-p`/`#dh-g`; trocar p ou g no meio da troca deixa os passos já exibidos com valores antigos até o usuário clicar "Reiniciar". Adicionar listeners em `#dh-p` e `#dh-g` que chamem `dhReset()` (e re-renderizem o box MITM se aplicável). Inserir junto ao listener existente do checkbox MITM (mesmo bloco `<script>`).
- **Critério de aceitação:** trocar p ou g zera a animação automaticamente; nenhum estado misto de valores; demais widgets inalterados.

### B3 — [BAIXA] RSA — desabilitar/avisar combinações com φ pequeno onde o fallback de e degenera
- **Âncora (única):** `e = 3;`
- **O quê:** para p=3,q=5 (φ=8) o fallback escolhe e=3 e d=3 (e==d), o que confunde didaticamente (cifra=decifra). Opção mínima: após calcular e/d, se `e === d`, anexar uma nota curta no `#rsa-msg-warn` (sem bloquear) explicando que com primos tão pequenos e pode coincidir com d — escolher primos maiores. Não alterar a matemática (está correta).
- **Critério de aceitação:** combinações degeneradas exibem aviso explicativo; round-trip continua ✓; pt-BR.

### B4 — [MÉDIA] NOVO exercício — cálculo RSA (reforça o widget) — **append**
- **Âncora (única):** `<div class="quiz" data-reveal>
        <p class="question">10. Por que o IPsec opera na camada de rede` (inserir o novo bloco **depois** do fechamento `</div>` deste exercício 10, antes de `</section>`)
- **O quê:** novo `data-reveal` "11.": dado p=3, q=11 (exemplo do livro, n=33, z=20, e=3), pedir para cifrar P=4 → resposta 4³ mod 33 = 31, e verificar a decifração com d=7. Markup conforme contrato: `<div class="quiz" data-reveal><p class="question">…</p><button class="reveal-btn">Mostrar resposta</button><div class="answer">…</div></div>`.
- **Restrição de orçamento:** mantém total em **11** (≤ 12). ✓
- **Critério de aceitação:** valores conferem (4³=64, 64 mod 33=31; 31⁷ mod 33=4); engine revela a resposta ao clicar; `verify_chapter.py` OK.

### B5 — [BAIXA] NOVO exercício — escopo firewall vs. IPsec (tema do spec) — **append**
- **Âncora (única):** inserir imediatamente após o bloco do exercício B4 (ou, se B4 não for feito, após o exercício 10), antes de `</section>`.
- **O quê:** novo `data-quiz` "12." de múltipla escolha contrastando o escopo de um firewall (perímetro/filtragem por regras, não protege contra ataques internos) com o do IPsec (proteção criptográfica fim-a-fim host/gateway na camada de rede). Uma `data-correct` + 3 distratores plausíveis + `.explanation`.
- **Restrição de orçamento:** com B4 o total chega a **12** (= limite). Se ambos B4 e B5 forem feitos, **não adicionar mais nenhum** exercício. Se só um workstream-B item de exercício for feito, ok.
- **Critério de aceitação:** total final de `data-quiz`+`data-reveal` ≤ 12; resposta correta marcada; engine destaca certo/errado; pt-BR.

---

## Coordenação A↔B (sem conflito)
- A só edita prosa expositiva (parágrafos/listas antes dos widgets e `source-ref`). B só edita `<style>`, markup/scripts de widget e a seção `exercises`. Âncoras de A1/A2 (texto §8.8), A3 (§8.9), A4 (§8.3 lista), A5 (§8.9 lista) **não** colidem com âncoras de B (CSS `.dh-step .highlight`, scripts DH/RSA, blocos de exercício).
- Após ambos: rodar `python3 scripts/verify_chapter.py chapters/cap8.html` (esperar OK) e abrir no browser para conferir os 4 widgets + exercícios novos (ou declarar "UI não verificada no browser").
- **Não commitar** sem pedido explícito do usuário.
