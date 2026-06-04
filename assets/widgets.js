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
