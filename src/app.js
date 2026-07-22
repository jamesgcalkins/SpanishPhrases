/**
 * Spanish Phrases — learn ~10 medium phrases/week, test written + sound both ways.
 */

const STORAGE_KEY = 'spanish_phrases_v1';
const WEEKLY_TARGET = 10;

/** @typedef {{ learned: string[], weekOffset: number, quizBest: Record<string, number> }} Store */

const app = document.getElementById('app');
/** @type {Array<{id:string,es:string,en:string,level?:string,tags?:string[]}>} */
let phrases = [];
let view = 'home'; // home | learn | quiz | bank
let learnIndex = 0;
let quiz = null;
let spanishVoice = null;

// ── Storage ──────────────────────────────────────────────
function loadStore() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return { learned: [], weekOffset: 0, quizBest: {} };
    const s = JSON.parse(raw);
    return {
      learned: Array.isArray(s.learned) ? s.learned : [],
      weekOffset: Number(s.weekOffset) || 0,
      quizBest: s.quizBest && typeof s.quizBest === 'object' ? s.quizBest : {},
    };
  } catch {
    return { learned: [], weekOffset: 0, quizBest: {} };
  }
}

function saveStore(s) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(s));
}

let store = loadStore();

// ── Week set (10 phrases) ────────────────────────────────
function weekStartIndex() {
  return ((store.weekOffset % Math.max(1, Math.floor(phrases.length / WEEKLY_TARGET))) * WEEKLY_TARGET);
}

function currentWeekPhrases() {
  const start = weekStartIndex();
  return phrases.slice(start, start + WEEKLY_TARGET);
}

function weekNumber() {
  return store.weekOffset + 1;
}

function learnedThisWeek() {
  const set = new Set(currentWeekPhrases().map((p) => p.id));
  return store.learned.filter((id) => set.has(id)).length;
}

function isLearned(id) {
  return store.learned.includes(id);
}

function markLearned(id) {
  if (!store.learned.includes(id)) {
    store.learned.push(id);
    saveStore(store);
  }
}

// ── Speech ───────────────────────────────────────────────
function pickSpanishVoice() {
  const voices = speechSynthesis.getVoices();
  spanishVoice =
    voices.find((v) => v.lang.toLowerCase().startsWith('es-es')) ||
    voices.find((v) => v.lang.toLowerCase().startsWith('es-mx')) ||
    voices.find((v) => v.lang.toLowerCase().startsWith('es')) ||
    null;
}

/** @param {string} text @param {{ slow?: boolean }} [opts] */
function speakSpanish(text, opts = {}) {
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = spanishVoice?.lang || 'es-ES';
  if (spanishVoice) u.voice = spanishVoice;
  // Normal ~0.92; slow for hard-to-catch phrases (browser min is often ~0.1–0.5)
  u.rate = opts.slow ? 0.55 : 0.92;
  speechSynthesis.speak(u);
}

/** @param {string} text @param {{ slow?: boolean }} [opts] */
function speakEnglish(text, opts = {}) {
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'en-US';
  u.rate = opts.slow ? 0.6 : 0.95;
  speechSynthesis.speak(u);
}

speechSynthesis.addEventListener('voiceschanged', pickSpanishVoice);
pickSpanishVoice();

// ── Utils ────────────────────────────────────────────────
function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function escapeHtml(s) {
  return String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

// ── Shell ────────────────────────────────────────────────
function render() {
  const week = currentWeekPhrases();
  const done = learnedThisWeek();
  const pct = Math.min(100, Math.round((done / WEEKLY_TARGET) * 100));

  app.innerHTML = `
    <div class="app">
      <header class="app-header">
        <div class="brand">
          <h1>Spanish Phrases</h1>
          <p>Medium phrases · ${phrases.length} in the bank · 10 per week</p>
        </div>
        <div class="week-card">
          <strong>Week ${weekNumber()}</strong>
          <span>${done} / ${WEEKLY_TARGET} learned this week</span>
          <div class="progress" aria-hidden="true"><i style="width:${pct}%"></i></div>
        </div>
      </header>

      <nav class="tabs" aria-label="Modes">
        <button type="button" data-view="home" class="${view === 'home' ? 'active' : ''}">Home</button>
        <button type="button" data-view="learn" class="${view === 'learn' ? 'active' : ''}">Learn</button>
        <button type="button" data-view="quiz" class="${view === 'quiz' ? 'active' : ''}">Test</button>
        <button type="button" data-view="bank" class="${view === 'bank' ? 'active' : ''}">This week</button>
      </nav>

      <main id="main"></main>
    </div>
  `;

  app.querySelectorAll('[data-view]').forEach((btn) => {
    btn.onclick = () => {
      view = btn.dataset.view;
      if (view === 'learn') learnIndex = Math.min(learnIndex, Math.max(0, week.length - 1));
      if (view === 'quiz') quiz = null;
      render();
    };
  });

  const main = document.getElementById('main');
  if (view === 'home') renderHome(main, week, done);
  else if (view === 'learn') renderLearn(main, week);
  else if (view === 'quiz') renderQuiz(main, week);
  else if (view === 'bank') renderBank(main, week);
}

function renderHome(el, week, done) {
  el.innerHTML = `
    <section class="panel">
      <h2>Goal: 10 medium phrases a week</h2>
      <p class="help">
        Real, currently used medium phrases — not tourist one-liners or textbook mash-ups.
        Learn with meaning + listen (use <strong>Slow</strong> if you can’t catch it), then test written and by sound — both directions.
      </p>
      <div class="actions">
        <button type="button" class="btn btn-primary" id="go-learn">Start learning</button>
        <button type="button" class="btn" id="go-quiz">Take a test</button>
      </div>
      <div class="actions" style="margin-top:18px">
        <button type="button" class="btn btn-ghost" id="prev-week">← Previous week set</button>
        <button type="button" class="btn btn-ghost" id="next-week">Next week set →</button>
      </div>
      <p class="help" style="margin-top:14px">
        Week ${weekNumber()} uses phrases ${weekStartIndex() + 1}–${weekStartIndex() + week.length}
        of ${phrases.length}. Learned this week: <strong>${done}/${WEEKLY_TARGET}</strong>.
      </p>
      <p class="help">Spanish voice: <span id="voice-label">checking…</span></p>
    </section>
  `;
  el.querySelector('#go-learn').onclick = () => { view = 'learn'; learnIndex = 0; render(); };
  el.querySelector('#go-quiz').onclick = () => { view = 'quiz'; quiz = null; render(); };
  el.querySelector('#prev-week').onclick = () => {
    store.weekOffset = Math.max(0, store.weekOffset - 1);
    saveStore(store);
    learnIndex = 0;
    render();
  };
  el.querySelector('#next-week').onclick = () => {
    const maxWeek = Math.max(0, Math.floor((phrases.length - 1) / WEEKLY_TARGET));
    store.weekOffset = Math.min(maxWeek, store.weekOffset + 1);
    saveStore(store);
    learnIndex = 0;
    render();
  };
  const voiceLabel = el.querySelector('#voice-label');
  pickSpanishVoice();
  voiceLabel.textContent = spanishVoice
    ? `${spanishVoice.name} (${spanishVoice.lang})`
    : 'No Spanish system voice found — browser may still speak with a fallback';
}

function renderLearn(el, week) {
  if (!week.length) {
    el.innerHTML = `<section class="panel"><p class="empty">No phrases in this week set.</p></section>`;
    return;
  }
  learnIndex = Math.max(0, Math.min(learnIndex, week.length - 1));
  const p = week[learnIndex];
  const learned = isLearned(p.id);

  el.innerHTML = `
    <section class="panel">
      <h2>Learn · ${learnIndex + 1} of ${week.length}</h2>
      <p class="help">Read the meaning, listen to Spanish, then mark it learned when it sticks.</p>
      <article class="phrase-card">
        <p class="phrase-es">${escapeHtml(p.es)}</p>
        <p class="phrase-en">${escapeHtml(p.en)}</p>
        <div class="meta-row">
          <span class="chip">${escapeHtml(p.level || 'medium')}</span>
          ${(p.tags || []).slice(0, 3).map((t) => `<span class="chip">${escapeHtml(t)}</span>`).join('')}
          ${learned ? '<span class="chip done">Learned</span>' : ''}
        </div>
      </article>
      <div class="actions">
        <button type="button" class="btn btn-primary" id="listen">▶ Listen</button>
        <button type="button" class="btn" id="listen-slow" title="Slower speech for hard-to-catch phrases">🐢 Slow</button>
        <button type="button" class="btn" id="mark">${learned ? '✓ Learned' : 'Mark learned'}</button>
      </div>
      <div class="nav-row">
        <button type="button" class="btn" id="prev" ${learnIndex === 0 ? 'disabled' : ''}>← Prev</button>
        <button type="button" class="btn" id="next" ${learnIndex >= week.length - 1 ? 'disabled' : ''}>Next →</button>
      </div>
    </section>
  `;

  el.querySelector('#listen').onclick = () => speakSpanish(p.es, { slow: false });
  el.querySelector('#listen-slow').onclick = () => speakSpanish(p.es, { slow: true });
  el.querySelector('#mark').onclick = () => {
    markLearned(p.id);
    render();
  };
  el.querySelector('#prev').onclick = () => { learnIndex--; render(); };
  el.querySelector('#next').onclick = () => { learnIndex++; render(); };
}

function renderBank(el, week) {
  el.innerHTML = `
    <section class="panel">
      <h2>This week’s 10</h2>
      <p class="help">Tap listen on any phrase. Learned items show a check.</p>
      <ul class="list">
        ${week.map((p, i) => `
          <li>
            <div>
              <p class="es">${i + 1}. ${escapeHtml(p.es)} ${isLearned(p.id) ? '✓' : ''}</p>
              <p class="en">${escapeHtml(p.en)}</p>
            </div>
            <div class="actions" style="margin:0; flex-shrink:0">
              <button type="button" class="btn" data-speak="${p.id}" title="Normal speed">▶</button>
              <button type="button" class="btn" data-speak-slow="${p.id}" title="Slow">🐢</button>
            </div>
          </li>
        `).join('')}
      </ul>
    </section>
  `;
  el.querySelectorAll('[data-speak]').forEach((btn) => {
    btn.onclick = () => {
      const p = week.find((x) => x.id === btn.dataset.speak);
      if (p) speakSpanish(p.es, { slow: false });
    };
  });
  el.querySelectorAll('[data-speak-slow]').forEach((btn) => {
    btn.onclick = () => {
      const p = week.find((x) => x.id === btn.dataset.speakSlow);
      if (p) speakSpanish(p.es, { slow: true });
    };
  });
}

// ── Quiz ─────────────────────────────────────────────────
const QUIZ_MODES = [
  { id: 'write-es-en', label: 'Written: Spanish → English', kind: 'write', prompt: 'es', answer: 'en' },
  { id: 'write-en-es', label: 'Written: English → Spanish', kind: 'write', prompt: 'en', answer: 'es' },
  { id: 'sound-es-en', label: 'Sound: Hear Spanish → pick English', kind: 'sound', prompt: 'es', answer: 'en', hear: 'es' },
  { id: 'sound-en-es', label: 'Sound: Hear English → pick Spanish', kind: 'sound', prompt: 'en', answer: 'es', hear: 'en' },
];

function renderQuiz(el, week) {
  if (!quiz) {
    el.innerHTML = `
      <section class="panel quiz-setup">
        <h2>Test mode</h2>
        <p class="help">Uses this week’s phrases (and fills wrong answers from the full bank). Four ways to practice.</p>
        <label>
          <span>Quiz type</span>
          <select id="mode">
            ${QUIZ_MODES.map((m) => `<option value="${m.id}">${escapeHtml(m.label)}</option>`).join('')}
          </select>
        </label>
        <label>
          <span>Questions</span>
          <select id="count">
            <option value="5">5</option>
            <option value="10" selected>10</option>
            <option value="${week.length}">All this week (${week.length})</option>
          </select>
        </label>
        <div class="actions">
          <button type="button" class="btn btn-primary" id="start">Start test</button>
        </div>
      </section>
    `;
    el.querySelector('#start').onclick = () => {
      const modeId = el.querySelector('#mode').value;
      const count = Number(el.querySelector('#count').value) || 10;
      startQuiz(modeId, count, week);
      render();
    };
    return;
  }

  if (quiz.finished) {
    const pct = Math.round((quiz.correct / quiz.total) * 100);
    el.innerHTML = `
      <section class="panel">
        <h2>Results</h2>
        <p class="phrase-es">${quiz.correct} / ${quiz.total} correct (${pct}%)</p>
        <p class="help">${escapeHtml(QUIZ_MODES.find((m) => m.id === quiz.modeId)?.label || '')}</p>
        <div class="actions">
          <button type="button" class="btn btn-primary" id="again">Try again</button>
          <button type="button" class="btn" id="setup">Change test</button>
          <button type="button" class="btn" id="learn">Back to learn</button>
        </div>
      </section>
    `;
    el.querySelector('#again').onclick = () => {
      startQuiz(quiz.modeId, quiz.total, week);
      render();
    };
    el.querySelector('#setup').onclick = () => { quiz = null; render(); };
    el.querySelector('#learn').onclick = () => { view = 'learn'; render(); };
    return;
  }

  const mode = QUIZ_MODES.find((m) => m.id === quiz.modeId);
  const item = quiz.items[quiz.index];
  const promptText = item.phrase[mode.prompt];
  const hidePromptText = mode.kind === 'sound';

  el.innerHTML = `
    <section class="panel">
      <p class="scoreline">Question ${quiz.index + 1} of ${quiz.total} · Score ${quiz.correct}</p>
      <h2>${escapeHtml(mode.label)}</h2>
      <div class="prompt-box">
        <p class="prompt-label">${mode.kind === 'sound' ? 'Listen, then choose' : mode.prompt === 'es' ? 'Spanish' : 'English'}</p>
        <p class="prompt-text" id="prompt">${hidePromptText ? '🔊 Tap play to hear the phrase' : escapeHtml(promptText)}</p>
      </div>
      ${mode.kind === 'sound' ? `<div class="actions">
        <button type="button" class="btn btn-primary" id="play">▶ Play</button>
        <button type="button" class="btn" id="play-slow">🐢 Slow</button>
      </div>` : ''}
      <div class="choices" id="choices">
        ${item.choices.map((c, i) => `
          <button type="button" class="choice" data-i="${i}">${escapeHtml(c.text)}</button>
        `).join('')}
      </div>
      <p class="feedback" id="feedback" hidden></p>
      <div class="actions">
        <button type="button" class="btn btn-primary" id="next" hidden>Next →</button>
      </div>
    </section>
  `;

  const play = (slow = false) => {
    if (mode.hear === 'es') speakSpanish(item.phrase.es, { slow });
    else speakEnglish(item.phrase.en, { slow });
  };
  if (mode.kind === 'sound') {
    el.querySelector('#play').onclick = () => play(false);
    el.querySelector('#play-slow').onclick = () => play(true);
    setTimeout(() => play(false), 200);
  }

  const feedback = el.querySelector('#feedback');
  const nextBtn = el.querySelector('#next');
  let answered = false;

  el.querySelectorAll('.choice').forEach((btn) => {
    btn.onclick = () => {
      if (answered) return;
      answered = true;
      const i = Number(btn.dataset.i);
      const choice = item.choices[i];
      const ok = choice.correct;
      if (ok) quiz.correct++;
      el.querySelectorAll('.choice').forEach((b, bi) => {
        b.disabled = true;
        if (item.choices[bi].correct) b.classList.add('correct');
        if (bi === i && !ok) b.classList.add('wrong');
      });
      feedback.hidden = false;
      feedback.className = `feedback ${ok ? 'ok' : 'no'}`;
      feedback.textContent = ok
        ? 'Correct'
        : `Answer: ${item.phrase[mode.answer]}`;
      nextBtn.hidden = false;
      // Reveal spoken Spanish after answer for sound/en prompts
      if (hidePromptText) {
        el.querySelector('#prompt').textContent = item.phrase.es;
      }
    };
  });

  nextBtn.onclick = () => {
    quiz.index++;
    if (quiz.index >= quiz.total) {
      quiz.finished = true;
      const key = quiz.modeId;
      const pct = Math.round((quiz.correct / quiz.total) * 100);
      store.quizBest[key] = Math.max(store.quizBest[key] || 0, pct);
      saveStore(store);
    }
    render();
  };
}

function startQuiz(modeId, count, week) {
  const mode = QUIZ_MODES.find((m) => m.id === modeId) || QUIZ_MODES[0];
  const pool = shuffle(week).slice(0, Math.min(count, week.length));
  const items = pool.map((phrase) => {
    const correctText = phrase[mode.answer];
    const distractors = shuffle(
      phrases.filter((p) => p.id !== phrase.id).map((p) => p[mode.answer])
    )
      .filter((t) => t !== correctText)
      .slice(0, 3);
    const choices = shuffle([
      { text: correctText, correct: true },
      ...distractors.map((t) => ({ text: t, correct: false })),
    ]);
    return { phrase, choices };
  });

  quiz = {
    modeId: mode.id,
    items,
    index: 0,
    correct: 0,
    total: items.length,
    finished: false,
  };
}

// Boot
async function boot() {
  app.innerHTML = `<div class="app"><p class="help" style="padding:2rem">Loading phrases…</p></div>`;
  try {
    const res = await fetch('./src/data/phrases.json');
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    phrases = await res.json();
    render();
  } catch (err) {
    app.innerHTML = `<div class="app"><section class="panel"><h2>Could not load phrases</h2><p class="help">${escapeHtml(err instanceof Error ? err.message : String(err))}. Serve this folder over http (not file://).</p></section></div>`;
  }
}

boot();
