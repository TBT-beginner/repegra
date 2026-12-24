(() => {
  "use strict";

  const CFG = window.REPEGRA_CONFIG || {};
  const PASS_RATE = Number(CFG.passRate || 70);
  const STORAGE_KEY_STATE = "repegra_v2_state";
  const STORAGE_KEY_ADMINS = "repegra_v2_admins";
  const STORAGE_KEY_LOCAL_USER = "repegra_v2_local_user";

  // 進研模試1月対策 キュレーションルート（STEP 1〜4）
  const JAN_CURATED_STEPS = [
    {
      step: "STEP 1",
      examId: "repegra_blindspot_21",
      title: "盲点チェック（21問）",
      desc: "1月模試で落としやすい頻出の盲点をまず短時間で総点検します。"
    },
    {
      step: "STEP 2",
      examId: "shinken_jan_q3_2019_2025",
      title: "1月過去問 第3問（62問）",
      desc: "2019〜2025年度の本物の高1・1月模試で出題形式と難度に慣れます。"
    },
    {
      step: "STEP 3",
      examId: "repegra_supplement_120",
      title: "不足分野ミックス補強（120問）",
      desc: "これまでの演習で手薄だった単元・複合問題を重点的に補強します。"
    },
    {
      step: "STEP 4",
      examId: "repegra_reorder_twins",
      title: "整序類題トレーニング（120問）",
      desc: "1月模試で差がつく語順整序をワンタップ並べかえで反復します。"
    }
  ];

  // 4列 × 2行（8タイル）のマッピング
  const LEVEL_TILES = [
    { id: "blindspot", label: "盲点21", examIds: ["repegra_blindspot_21"] },
    { id: "supplement", label: "補強120", examIds: ["repegra_supplement_120"] },
    { id: "insight_twins", label: "類題\n1200", examIds: ["repegra_insight_twins"] },
    { id: "reorder_twins", label: "整序\n類題", examIds: ["repegra_reorder_twins"] },
    { id: "shinken_jan", label: "1月\n過去問", examIds: ["shinken_jan_q3_2019_2025"] },
    { id: "shinken_nov", label: "11月\n過去問", examIds: ["shinken_nov_q3_2020_2025"] },
    { id: "solved_24", label: "既習\n24回", examIds: ["repegra_solved_24sessions"] },
    { id: "insight_full", label: "Insight\n全問", examIds: ["insight_4c_full", "insight_reorder_full"] }
  ];

  // =========================================================================
  // 状態管理
  // =========================================================================
  const state = {
    firebaseReady: false,
    auth: null,
    db: null,
    user: null,
    isAdmin: false,
    teacherModeAllOpen: true,
    admins: [],

    manifest: null,
    examCache: new Map(),

    currentView: "auth",
    topMode: "immediate",
    skill: "reading",
    currentTileId: LEVEL_TILES[0].id,
    currentExamId: null,

    // フィルタ・ミニセット制御
    currentSectionFilter: "all",
    seasonFilter: "all",
    starsFilter: "all",
    statusFilter: "all",
    practiceMode: "immediate", // immediate | batch | review
    chunkSize: 10,             // 10 | 20 | 1 | "all"
    setIndex: 0,               // 10/20問セット番号
    focusIndex: 0,             // 1問集中モードのインデックス
    shuffleKeys: null,         // ランダム10問時のキー配列
    revengeKeys: null,         // 誤答即リベンジ時のキー配列

    // 現在の演習データ
    filteredPool: [],          // フィルタ後の全問題 [{ key, q, sec, passage }]
    visibleQuestions: [],      // 現在画面に表示中の問題 [{ key, q, sec, passage, flatIndex }]
    answers: {},               // qKey -> 1..4 or string
    revealed: {},              // qKey -> true
    flagged: {},               // qKey -> true
    reorderDraft: {},          // qKey -> [wordIdx, ...]
    graded: false,
    kbIndex: 0,

    // 今日の達成 & 連続正解
    daily: { date: "", count: 0, streak: 0, bestStreak: 0 },

    // タイマー
    elapsedSec: 0,
    timerId: null,

    // 保存済みレコード
    attempts: {},
    passedStages: {}
  };

  // =========================================================================
  // ヘルパー
  // =========================================================================
  const $ = (id) => document.getElementById(id);
  const esc = (s) =>
    String(s ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");

  function todayStr() {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  }

  function fmtTime(sec) {
    const s = Math.max(0, Math.floor(sec || 0));
    const m = Math.floor(s / 60);
    const r = s % 60;
    return `${String(m).padStart(2, "0")}:${String(r).padStart(2, "0")}`;
  }

  function fmtDate(iso) {
    if (!iso) return "—";
    const d = new Date(iso);
    if (Number.isNaN(d.getTime())) return "—";
    const y = d.getFullYear();
    const mo = String(d.getMonth() + 1).padStart(2, "0");
    const da = String(d.getDate()).padStart(2, "0");
    const hh = String(d.getHours()).padStart(2, "0");
    const mm = String(d.getMinutes()).padStart(2, "0");
    return `${y}/${mo}/${da} ${hh}:${mm}`;
  }

  function qKey(q, idx) {
    return String(q.id || `q${q.qNum ?? idx}`);
  }

  function normText(s) {
    return String(s || "")
      .trim()
      .toLowerCase()
      .replace(/[.,!?;:"'’`]/g, "")
      .replace(/\s+/g, " ");
  }

  function isCorrectAnswer(q, userVal) {
    if (userVal === undefined || userVal === null || userVal === "") return false;
    if (q.options && q.options.length > 0 && typeof q.answer === "number") {
      return Number(userVal) === q.answer;
    }
    const target = normText(q.answerText || (q.answer != null ? q.answer : ""));
    return !!target && normText(userVal) === target;
  }

  function getAnswerLabel(q) {
    if (q.options && q.options.length > 0 && typeof q.answer === "number") {
      return `${q.answer}: ${q.options[q.answer - 1] || ""}`;
    }
    return q.answerText || "";
  }

  function fillBlankSentence(q) {
    const raw = String(q.stem || "");
    const ans =
      q.options && q.options.length > 0 && typeof q.answer === "number"
        ? q.options[q.answer - 1] || ""
        : q.answerText || "";
    if (!ans) return raw;
    if (/\([^()]*\/[^()]*\)/.test(raw)) {
      return raw.replace(/^並べかえ[:：]\s*/, "").replace(/\([^()]*\/[^()]*\)/, ans);
    }
    if (/\(\s*\d*\s*\)/.test(raw)) {
      return raw.replace(/\(\s*\d*\s*\)/, ans);
    }
    return q.translation && /^[A-Za-z]/.test(q.translation) ? q.translation : `${raw} ${ans}`;
  }

  // 語順整序問題から ( w1 / w2 / w3 ... ) の語群を抽出
  function parseReorderWords(q) {
    if (q.options && q.options.length > 0) return null;
    const stem = String(q.stem || "");
    const m = stem.match(/\(([^()]*\/[^()]*)\)/);
    if (!m) return null;
    const parts = m[1]
      .split("/")
      .map((w) => w.trim())
      .filter(Boolean);
    return parts.length >= 2 ? parts : null;
  }

  function flattenExamQuestions(exam) {
    const list = [];
    if (!exam) return list;
    (exam.sections || []).forEach((sec) => {
      if (sec.type === "passage_group" && Array.isArray(sec.passages)) {
        sec.passages.forEach((p) => {
          (p.questions || []).forEach((q) => {
            list.push({ key: qKey(q, list.length), q, sec, passage: p });
          });
        });
      } else {
        (sec.questions || []).forEach((q) => {
          list.push({ key: qKey(q, list.length), q, sec, passage: null });
        });
      }
    });
    return list;
  }

  function getPrimaryAdmins() {
    return (CFG.primaryAdmins || []).map((e) => e.toLowerCase());
  }

  function loadLocalAdmins() {
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY_ADMINS) || "[]");
      return Array.isArray(saved) ? saved : [];
    } catch {
      return [];
    }
  }

  function saveLocalAdmins(list) {
    localStorage.setItem(STORAGE_KEY_ADMINS, JSON.stringify(list));
  }

  function checkIsAdmin(email) {
    if (!email) return false;
    const low = email.toLowerCase();
    if (state.user && state.user.isDemoAdmin) return true;
    return getPrimaryAdmins().includes(low) || state.admins.map((e) => e.toLowerCase()).includes(low);
  }

  function getLocalStateStore() {
    try {
      return JSON.parse(localStorage.getItem(STORAGE_KEY_STATE) || "{}");
    } catch {
      return {};
    }
  }

  function saveLocalStateStore(store) {
    try {
      localStorage.setItem(STORAGE_KEY_STATE, JSON.stringify(store));
    } catch (e) {
      console.warn("localStorage save failed", e);
    }
  }

  function loadUserAttempts() {
    if (!state.user) return;
    const all = getLocalStateStore();
    const bucket = all[state.user.uid] || { attempts: {}, passedStages: {}, flagged: {}, daily: null };
    state.attempts = bucket.attempts || {};
    state.passedStages = bucket.passedStages || {};
    state.flagged = bucket.flagged || {};
    const today = todayStr();
    if (bucket.daily && bucket.daily.date === today) {
      state.daily = {
        date: today,
        count: Number(bucket.daily.count || 0),
        streak: Number(bucket.daily.streak || 0),
        bestStreak: Number(bucket.daily.bestStreak || 0)
      };
    } else {
      state.daily = { date: today, count: 0, streak: 0, bestStreak: 0 };
    }
  }

  function persistUserAttempts() {
    if (!state.user) return;
    const all = getLocalStateStore();
    all[state.user.uid] = {
      uid: state.user.uid,
      email: state.user.email,
      displayName: state.user.displayName || state.user.email,
      attempts: state.attempts,
      passedStages: state.passedStages,
      flagged: state.flagged,
      daily: state.daily
    };
    saveLocalStateStore(all);
  }

  // =========================================================================
  // Firebase 初期化（未設定なら自動でローカルデモモード）
  // =========================================================================
  function initFirebase() {
    const fb = CFG.firebase || {};
    const hasConfig =
      fb.apiKey && fb.projectId && !String(fb.apiKey).includes("YOUR_");

    state.admins = loadLocalAdmins();

    if (hasConfig && window.firebase && typeof window.firebase.initializeApp === "function") {
      try {
        if (!window.firebase.apps.length) {
          window.firebase.initializeApp(fb);
        }
        state.auth = window.firebase.auth();
        state.db = window.firebase.firestore();
        state.firebaseReady = true;

        const domains = (CFG.allowedDomains || []).filter(Boolean);
        $("authModeNote").textContent = domains.length
          ? `許可ドメイン（${domains.join(", ")}）の Google アカウントでログインできます。`
          : "Google アカウントでログインすると、学習履歴がクラウドに自動保存されます。";

        state.auth.onAuthStateChanged(async (u) => {
          if (u) {
            if (domains.length > 0) {
              const ok = domains.some((d) =>
                (u.email || "").toLowerCase().endsWith("@" + d.toLowerCase())
              );
              if (!ok) {
                alert(`許可されていないドメインのアカウントです。\n許可ドメイン: ${domains.join(", ")}`);
                await state.auth.signOut();
                return;
              }
            }
            await onSignedIn({
              uid: u.uid,
              email: u.email || "",
              displayName: u.displayName || u.email || "",
              isDemo: false
            });
          } else {
            showView("auth");
          }
        });
        return;
      } catch (e) {
        console.warn("Firebase init failed, fallback to local mode:", e);
      }
    }

    state.firebaseReady = false;
    $("localAuthRow").hidden = false;
    $("btnGoogleLogin").textContent = "ローカル学習モードで始める（Firebase未設定）";
    $("authModeNote").textContent =
      "現在はローカル保存モードです。firebase-config.js に Firebase 設定を入力すると Google ログイン & Firestore 同期が有効になります。";

    const savedLocal = localStorage.getItem(STORAGE_KEY_LOCAL_USER);
    if (savedLocal) {
      try {
        const parsed = JSON.parse(savedLocal);
        if (parsed && parsed.uid) {
          onSignedIn(parsed);
          return;
        }
      } catch {}
    }
    showView("auth");
  }

  async function onSignedIn(userObj) {
    state.user = userObj;
    if (state.firebaseReady && state.db) {
      try {
        const doc = await state.db.collection("config").doc("admins").get();
        if (doc.exists && Array.isArray(doc.data().emails)) {
          state.admins = doc.data().emails;
          saveLocalAdmins(state.admins);
        }
      } catch {}
    }
    state.isAdmin = checkIsAdmin(userObj.email);
    loadUserAttempts();

    if (state.firebaseReady && state.db && !userObj.isDemo) {
      try {
        const snap = await state.db
          .collection("users")
          .doc(userObj.uid)
          .collection("attempts")
          .get();
        snap.forEach((d) => {
          const data = d.data();
          const local = state.attempts[d.id];
          if (!local || (data.updatedAt || "") > (local.updatedAt || "")) {
            state.attempts[d.id] = data;
          }
          if (data.passed && data.examId) state.passedStages[data.examId] = true;
        });
        persistUserAttempts();
      } catch (e) {
        console.warn("Firestore attempts load skipped:", e);
      }
    }

    updateHeader();
    await ensureManifestLoaded();
    renderTopView();
    showView("top");
  }

  // =========================================================================
  // データ読み込み
  // =========================================================================
  async function ensureManifestLoaded() {
    if (state.manifest) return;
    try {
      const res = await fetch("data/manifest.json");
      if (!res.ok) throw new Error("manifest HTTP " + res.status);
      state.manifest = await res.json();
    } catch {
      state.manifest = buildManifestFromGlobalBank();
    }
    const total = state.manifest?.totalQuestions || 0;
    const countExams = state.manifest?.exams?.length || 0;
    $("topStatsText").textContent = `全 ${countExams} セット ／ 収録 ${total.toLocaleString()} 問（2色刷り教材モード）`;
  }

  function buildManifestFromGlobalBank() {
    const bank = window.QUESTION_BANK || [];
    const groups = new Map();
    bank.forEach((q) => {
      const key = q.exam_group || q.category || "default";
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(q);
    });
    const exams = [];
    groups.forEach((qs, key) => {
      exams.push({
        examId: `local_${key}`,
        file: null,
        title: key,
        year: "Local",
        session: key,
        totalQuestions: qs.length,
        _inlineQuestions: qs
      });
    });
    return { schemaVersion: "1.0", totalQuestions: bank.length, exams };
  }

  async function loadExam(examId) {
    if (state.examCache.has(examId)) return state.examCache.get(examId);
    const meta = (state.manifest?.exams || []).find((e) => e.examId === examId);
    if (!meta) return null;
    if (meta.file) {
      const res = await fetch(meta.file);
      if (!res.ok) throw new Error("Exam load failed: " + meta.file);
      const data = await res.json();
      state.examCache.set(examId, data);
      return data;
    }
    const byUnit = new Map();
    (meta._inlineQuestions || []).forEach((q, idx) => {
      const unit = q.unit || q.category || "一般";
      if (!byUnit.has(unit)) byUnit.set(unit, []);
      byUnit.get(unit).push({
        id: q.id || `lq_${idx}`,
        qNum: idx + 1,
        questionType: q.options && q.options.length ? "mcq" : "input",
        stem: q.question || q.prompt || "",
        isDialogue: false,
        options: q.options || [],
        answer: typeof q.answer_index === "number" ? q.answer_index + 1 : null,
        answerText: q.answer || "",
        translation: q.translation || "",
        keyPoint: q.key_point || "",
        explanation: q.explanation || "",
        optionNotes: [],
        unit,
        stars: q.stars || 2,
        season: q.season || "jan"
      });
    });
    const sections = [];
    let sNum = 1;
    byUnit.forEach((qs, unit) => {
      sections.push({
        id: `sec${sNum}`,
        number: sNum,
        title: `セクション${sNum}：${unit}`,
        instruction: "最も適切なものを選びなさい。",
        type: "single_choice",
        questions: qs
      });
      sNum++;
    });
    const data = {
      examId,
      examType: "reading",
      title: meta.title,
      totalQuestions: meta.totalQuestions,
      sections
    };
    state.examCache.set(examId, data);
    return data;
  }

  // =========================================================================
  // 画面切替 & ヘッダー
  // =========================================================================
  function showView(name) {
    state.currentView = name;
    $("viewAuth").hidden = name !== "auth";
    $("viewTop").hidden = name !== "top";
    $("viewPractice").hidden = name !== "practice";
    $("viewAdmin").hidden = name !== "admin";
    $("appHeader").hidden = name === "auth";
    updateHeader();
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function updateHeader() {
    $("brandTitle").textContent = CFG.appTitle || "repegra｜英語問題演習";
    $("brandBadge").textContent = CFG.badgeChar || "英";
    $("headerUserEmail").textContent = state.user ? state.user.email : "";
    $("btnBackTop").hidden = state.currentView === "top" || state.currentView === "auth";
    $("btnAdminDash").hidden = !state.isAdmin;
    $("btnTeacherMode").hidden = !state.isAdmin;
    $("btnTeacherMode").textContent = state.teacherModeAllOpen
      ? "先生モード: 全開放"
      : "生徒視点テスト中";
    $("teacherStatusBadge").hidden = !state.isAdmin;
    $("teacherStatusBadge").textContent = state.teacherModeAllOpen
      ? "先生モード: 全開放"
      : "生徒視点テスト中";
  }

  // =========================================================================
  // トップ（キュレーション + 4×2 タイル + 外部リンク）
  // =========================================================================
  function renderTopView() {
    // 今日の学習バッジ
    const topToday = $("topTodayPill");
    if (topToday) {
      if (state.daily.count > 0) {
        topToday.hidden = false;
        topToday.textContent = `今日 ${state.daily.count}問解答${state.daily.bestStreak >= 3 ? ` ／ 最大${state.daily.bestStreak}連続正解` : ""}`;
      } else {
        topToday.hidden = true;
      }
    }

    // 進研模試1月対策 キュレーションメニュー
    const curatedEl = $("curatedStepsGrid");
    if (curatedEl) {
      curatedEl.innerHTML = JAN_CURATED_STEPS.map((s) => {
        const rec = state.attempts[s.examId];
        const passed = !!state.passedStages[s.examId];
        let statusHtml = `<span class="curated-status">未着手</span>`;
        if (passed) {
          statusHtml = `<span class="curated-status ok">★合格 (${rec?.rate ?? 0}%)</span>`;
        } else if (rec && rec.answered > 0) {
          statusHtml = `<span class="curated-status">進行中 ${rec.answered}/${rec.total}</span>`;
        }
        return `
          <button type="button" class="curated-card ${passed ? "is-passed" : ""}" data-exam-id="${esc(s.examId)}">
            <div class="curated-card-top">
              <span class="curated-step-num">${esc(s.step)}</span>
              ${statusHtml}
            </div>
            <div class="curated-card-title">${esc(s.title)} →</div>
            <div class="curated-card-sub">${esc(s.desc)}</div>
          </button>`;
      }).join("");

      curatedEl.querySelectorAll(".curated-card").forEach((btn) => {
        btn.addEventListener("click", async () => {
          state.skill = "reading";
          state.practiceMode = state.topMode;
          syncSkillPills();
          syncPracticeModePills();
          await openExam(btn.dataset.examId);
          showView("practice");
        });
      });
    }

    const grid = $("levelGrid");
    grid.innerHTML = LEVEL_TILES.map((t) => {
      const done = t.examIds.some((id) => state.passedStages[id]);
      return `<button class="level-tile ${done ? "is-unlocked-done" : ""}" data-tile="${esc(t.id)}">${esc(t.label).replace(/\n/g, "<br>")}</button>`;
    }).join("");

    grid.querySelectorAll(".level-tile").forEach((btn) => {
      btn.addEventListener("click", () => openTile(btn.dataset.tile));
    });

    const ext = $("extLinksGrid");
    ext.innerHTML = (CFG.externalLinks || [])
      .map(
        (l) => `
      <a class="ext-card" href="${esc(l.url)}" target="_blank" rel="noopener noreferrer">
        <span class="ext-tag">${esc(l.label)}</span>
        <h3>${esc(l.title)} ↗</h3>
        <p>${esc(l.desc)}</p>
      </a>`
      )
      .join("");
  }

  async function openTile(tileId) {
    const tile = LEVEL_TILES.find((t) => t.id === tileId);
    if (!tile) return;
    state.currentTileId = tileId;
    state.skill = "reading";
    state.practiceMode = state.topMode;
    syncSkillPills();
    syncPracticeModePills();

    const available = tile.examIds.filter((id) =>
      (state.manifest?.exams || []).some((e) => e.examId === id)
    );
    const examId = available[0] || state.manifest?.exams?.[0]?.examId;
    if (!examId) return;

    await openExam(examId);
    showView("practice");
  }

  // =========================================================================
  // 演習画面
  // =========================================================================
  function populateExamSelect() {
    const sel = $("examSelect");
    const exams = state.manifest?.exams || [];
    sel.innerHTML = exams
      .map(
        (e) =>
          `<option value="${esc(e.examId)}" ${e.examId === state.currentExamId ? "selected" : ""}>${esc(e.title)}</option>`
      )
      .join("");
  }

  function populateSectionFilter(exam) {
    const sel = $("sectionFilter");
    const secs = exam?.sections || [];
    const totalAnswered = Object.keys(state.answers).filter((k) => state.answers[k] !== "").length;
    sel.innerHTML =
      `<option value="all">全大問（${totalAnswered}/${exam?.totalQuestions || 0}問）</option>` +
      secs
        .map((s) => {
          let qs = [];
          if (s.type === "passage_group") {
            (s.passages || []).forEach((p) => (qs = qs.concat(p.questions || [])));
          } else {
            qs = s.questions || [];
          }
          const done = qs.filter((q, i) => {
            const val = state.answers[qKey(q, i)];
            return val !== undefined && val !== null && val !== "";
          }).length;
          return `<option value="${esc(s.id)}" ${s.id === state.currentSectionFilter ? "selected" : ""}>${esc(s.title)}（${done}/${qs.length}）</option>`;
        })
        .join("");
  }

  async function openExam(examId, opts = {}) {
    stopTimer();
    state.currentExamId = examId;
    state.currentSectionFilter = opts.sectionFilter || "all";
    state.seasonFilter = opts.seasonFilter || "all";
    state.starsFilter = opts.starsFilter || "all";
    state.statusFilter = opts.statusFilter || "all";
    state.shuffleKeys = null;
    state.revengeKeys = null;
    state.reorderDraft = {};
    state.setIndex = 0;
    state.focusIndex = 0;

    $("seasonFilter").value = state.seasonFilter;
    $("starsFilter").value = state.starsFilter;
    $("statusFilter").value = state.statusFilter;
    populateExamSelect();

    if (state.skill === "listening") {
      renderListeningPlaceholder();
      return;
    }

    const exam = await loadExam(examId);
    if (!exam) return;

    // 途中再開データ復元
    const saved = state.attempts[examId];
    state.answers = saved ? { ...(saved.answers || {}) } : {};
    state.revealed = saved ? { ...(saved.revealed || {}) } : {};
    state.graded = false;
    state.elapsedSec = saved ? Number(saved.elapsedSec || 0) : 0;
    $("timerVal").textContent = fmtTime(state.elapsedSec);

    // 問題数に応じてミニセット単位を自動設定（26問以上はデフォルト10問ずつでだれない！）
    if (opts.chunkSize !== undefined) {
      state.chunkSize = opts.chunkSize;
    } else {
      state.chunkSize = (exam.totalQuestions || 0) > 25 ? 10 : "all";
    }
    syncChunkPills();
    populateSectionFilter(exam);

    if (opts.shuffle10) {
      computeFilteredPool();
      startRandom10(false);
    } else {
      computeFilteredPool();
      jumpToFirstUnfinishedSet(false);
    }

    renderStageBar();
    renderPractice();
    focusFirstUnanswered();
  }

  function computeFilteredPool() {
    const exam = state.examCache.get(state.currentExamId);
    const all = flattenExamQuestions(exam);
    const pool = all.filter((item) => {
      const { key, q, sec } = item;
      if (state.revengeKeys) {
        return state.revengeKeys.includes(key);
      }
      if (state.currentSectionFilter !== "all" && sec.id !== state.currentSectionFilter) return false;
      if (state.seasonFilter !== "all" && q.season && q.season !== state.seasonFilter) return false;
      if (state.starsFilter !== "all" && String(q.stars || "") !== state.starsFilter) return false;

      const val = state.answers[key];
      const hasAns = val !== undefined && val !== null && val !== "";
      const isWrong = hasAns && !isCorrectAnswer(q, val);

      if (state.practiceMode === "review") {
        if (!state.flagged[key] && !isWrong) return false;
      }
      if (state.statusFilter === "unanswered" && hasAns) return false;
      if (state.statusFilter === "wrong" && !isWrong && !state.flagged[key]) return false;
      return true;
    });

    if (state.shuffleKeys) {
      const byKey = new Map(all.map((it) => [it.key, it]));
      state.filteredPool = state.shuffleKeys.map((k) => byKey.get(k)).filter(Boolean);
    } else {
      state.filteredPool = pool;
    }
  }

  function startRandom10(shouldRender = true) {
    state.revengeKeys = null;
    state.shuffleKeys = null;
    computeFilteredPool();
    const pool = state.filteredPool;
    if (!pool.length) {
      alert("条件に一致する問題がありません。フィルタを緩めてください。");
      return;
    }
    const unanswered = pool.filter((it) => {
      const v = state.answers[it.key];
      return v === undefined || v === null || v === "";
    });
    const answered = pool.filter((it) => {
      const v = state.answers[it.key];
      return v !== undefined && v !== null && v !== "";
    });
    const pick = (arr) => {
      const copy = arr.slice();
      for (let i = copy.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
      }
      return copy;
    };
    const picked = [...pick(unanswered), ...pick(answered)].slice(0, 10);
    state.shuffleKeys = picked.map((it) => it.key);
    state.chunkSize = 10;
    state.setIndex = 0;
    state.focusIndex = 0;
    state.graded = false;
    syncChunkPills();
    computeFilteredPool();
    if (shouldRender) {
      renderPractice();
      focusFirstUnanswered();
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
  }

  function getTotalSets() {
    if (state.chunkSize === "all" || state.chunkSize === 1) return 1;
    return Math.max(1, Math.ceil(state.filteredPool.length / Number(state.chunkSize)));
  }

  function jumpToFirstUnfinishedSet(shouldRender = true) {
    if (state.chunkSize === "all") {
      state.setIndex = 0;
      return;
    }
    const firstUnans = state.filteredPool.findIndex((it) => {
      const v = state.answers[it.key];
      return v === undefined || v === null || v === "";
    });
    if (state.chunkSize === 1) {
      state.focusIndex = firstUnans >= 0 ? firstUnans : 0;
    } else {
      const size = Number(state.chunkSize);
      state.setIndex = firstUnans >= 0 ? Math.floor(firstUnans / size) : 0;
    }
    if (shouldRender) {
      renderPractice();
      focusFirstUnanswered();
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
  }

  function renderListeningPlaceholder() {
    $("sectionFilter").innerHTML = `<option value="all">リスニング準備中</option>`;
    $("setNavBar").hidden = true;
    $("jumpBar").innerHTML = "";
    $("scoreBanner").hidden = true;
    $("practiceFooter").innerHTML = "";
    $("practiceContent").innerHTML = `
      <div class="empty-state">
        <h3 style="margin-top:0; color:var(--ink);">リスニング問題データ準備中</h3>
        <p style="font-size:13px;">
          <code>data/listening_template.json</code> と同じ形式の JSON を追加すると、
          音声プレーヤー・<code>situation</code>・折りたたみ式スクリプト／和訳付きでそのまま演習できます。
        </p>
        <button class="btn btn-pink" id="btnBackReading">リーディングに戻る</button>
      </div>`;
    const btn = $("btnBackReading");
    if (btn) {
      btn.addEventListener("click", () => {
        state.skill = "reading";
        syncSkillPills();
        openExam(state.currentExamId);
      });
    }
  }

  function isStageUnlocked(index) {
    if (state.isAdmin && state.teacherModeAllOpen) return true;
    if (index === 0) return true;
    const exams = state.manifest?.exams || [];
    const prev = exams[index - 1];
    return !!(prev && state.passedStages[prev.examId]);
  }

  function renderStageBar() {
    const exams = state.manifest?.exams || [];
    const box = $("stagePills");
    box.innerHTML =
      `<span class="stage-label">ステージ：</span>` +
      exams
        .map((e, i) => {
          const unlocked = isStageUnlocked(i);
          const passed = !!state.passedStages[e.examId];
          const active = e.examId === state.currentExamId;
          const cls = [
            "stage-pill",
            active ? "is-active" : "",
            passed ? "is-passed" : "",
            !unlocked ? "is-locked" : ""
          ]
            .filter(Boolean)
            .join(" ");
          return `<button class="${cls}" data-exam-id="${esc(e.examId)}" ${unlocked ? "" : "disabled"}>
            ${unlocked ? "" : "🔒 "}${esc(e.session || e.title)}${passed ? ' <span class="pass-star">★合格</span>' : ""}
          </button>`;
        })
        .join("");

    box.querySelectorAll(".stage-pill").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (!btn.disabled) openExam(btn.dataset.examId);
      });
    });
  }

  function renderSetNavBar() {
    const nav = $("setNavBar");
    $("btnResetOrder").hidden = !state.shuffleKeys && !state.revengeKeys;

    if (state.revengeKeys) {
      nav.hidden = false;
      $("btnPrevSet").hidden = true;
      $("btnNextSet").hidden = true;
      $("btnJumpUnfinishedSet").hidden = true;
      $("setSelect").hidden = true;
      $("setSummaryMeta").textContent = `🔥 誤答リベンジ中（${state.filteredPool.length}問）`;
      return;
    }

    if (state.shuffleKeys) {
      nav.hidden = false;
      $("btnPrevSet").hidden = true;
      $("btnNextSet").hidden = true;
      $("btnJumpUnfinishedSet").hidden = true;
      $("setSelect").hidden = true;
      $("setSummaryMeta").textContent = `🎲 ランダム抽出 10問チャレンジ`;
      return;
    }

    const totalSets = getTotalSets();
    if (state.chunkSize === "all" || state.chunkSize === 1 || totalSets <= 1) {
      nav.hidden = true;
      return;
    }

    nav.hidden = false;
    $("btnPrevSet").hidden = false;
    $("btnNextSet").hidden = false;
    $("btnJumpUnfinishedSet").hidden = false;
    $("setSelect").hidden = false;

    const size = Number(state.chunkSize);
    state.setIndex = Math.max(0, Math.min(totalSets - 1, state.setIndex));
    $("btnPrevSet").disabled = state.setIndex <= 0;
    $("btnNextSet").disabled = state.setIndex >= totalSets - 1;
    $("btnPrevSet").textContent = `← 前の${size}問`;
    $("btnNextSet").textContent = `次の${size}問 →`;

    const sel = $("setSelect");
    const optsHtml = [];
    let clearedSets = 0;
    for (let i = 0; i < totalSets; i++) {
      const start = i * size;
      const slice = state.filteredPool.slice(start, start + size);
      let ans = 0;
      let ok = 0;
      slice.forEach((it) => {
        const v = state.answers[it.key];
        if (v !== undefined && v !== null && v !== "") {
          ans++;
          if (isCorrectAnswer(it.q, v)) ok++;
        }
      });
      const doneAll = slice.length > 0 && ans === slice.length;
      const cleared = doneAll && Math.round((ok / slice.length) * 100) >= PASS_RATE;
      if (cleared) clearedSets++;
      const status = cleared
        ? `★クリア (${ok}/${slice.length})`
        : ans > 0
        ? `進行中 ${ans}/${slice.length}`
        : `未着手`;
      optsHtml.push(
        `<option value="${i}" ${i === state.setIndex ? "selected" : ""}>セット ${i + 1}（${start + 1}〜${start + slice.length}問）｜${status}</option>`
      );
    }
    sel.innerHTML = optsHtml.join("");
    $("setSummaryMeta").textContent = `全 ${totalSets} セット中 ${clearedSets} セットクリア`;
  }

  function renderPractice() {
    const exam = state.examCache.get(state.currentExamId);
    if (!exam) return;

    computeFilteredPool();
    populateSectionFilter(exam);
    renderSetNavBar();

    const container = $("practiceContent");
    const footer = $("practiceFooter");

    if (!state.filteredPool.length) {
      state.visibleQuestions = [];
      container.innerHTML = `<div class="empty-state">
        <p style="margin:0 0 12px;">現在の絞り込み条件に該当する問題がありません。</p>
        <button type="button" class="btn btn-soft" id="btnResetFiltersEmpty">絞り込みを解除する</button>
      </div>`;
      footer.innerHTML = "";
      const resetBtn = $("btnResetFiltersEmpty");
      if (resetBtn) {
        resetBtn.addEventListener("click", () => {
          state.currentSectionFilter = "all";
          state.seasonFilter = "all";
          state.starsFilter = "all";
          state.statusFilter = "all";
          state.practiceMode = "immediate";
          state.revengeKeys = null;
          state.shuffleKeys = null;
          $("seasonFilter").value = "all";
          $("starsFilter").value = "all";
          $("statusFilter").value = "all";
          syncPracticeModePills();
          renderPractice();
        });
      }
      renderJumpBar();
      updateProgressAndScore();
      return;
    }

    // 表示するスライスを決定
    let slice = [];
    if (state.chunkSize === 1) {
      state.focusIndex = Math.max(0, Math.min(state.filteredPool.length - 1, state.focusIndex));
      slice = [state.filteredPool[state.focusIndex]];
    } else if (state.chunkSize === "all") {
      slice = state.filteredPool;
    } else {
      const size = Number(state.chunkSize);
      const totalSets = getTotalSets();
      state.setIndex = Math.max(0, Math.min(totalSets - 1, state.setIndex));
      slice = state.filteredPool.slice(state.setIndex * size, (state.setIndex + 1) * size);
    }

    const visible = slice.map((it, i) => ({ ...it, flatIndex: i }));
    state.visibleQuestions = visible;

    // 1問集中モードのヒント更新
    if (state.chunkSize === 1) {
      $("kbHintText").innerHTML =
        `1問集中モード：<kbd>1</kbd>〜<kbd>4</kbd> で解答 ／ <kbd>Enter</kbd>・<kbd>→</kbd> で次の問題 ／ <kbd>←</kbd> で前の問題 ／ 解説内の英単語ドラッグで Weblio 検索。`;
    } else {
      $("kbHintText").innerHTML =
        `操作ヒント：<kbd>1</kbd>〜<kbd>4</kbd> で解答 ／ <kbd>Enter</kbd>・<kbd>↓</kbd> で次の問題 ／ <kbd>↑</kbd> で前の問題 ／ 解説内の英単語ドラッグで Weblio 検索。`;
    }

    // 描画：1問集中モード or セクション／長文2ペインモード
    let html = "";
    if (state.chunkSize === 1) {
      const item = visible[0];
      if (item.passage) {
        html = renderPassageGroupHtml(item.sec, item.passage, [item]);
      } else {
        html = `<div class="focus-mode-wrap">
          <div class="sec-header">
            <div>
              <h2 class="sec-title">${esc(item.sec.title)}</h2>
              <p class="sec-inst">${esc(item.sec.instruction || "")}</p>
            </div>
          </div>
          ${renderQuestionCard(item.q, item.key, 0)}
        </div>`;
      }
    } else {
      // 連続する (sec, passage) でグループ化して描画（番号順でもシャッフルでも綺麗に表示）
      const groups = [];
      visible.forEach((item) => {
        const gid = `${item.sec.id}::${item.passage ? item.passage.id || item.passage.label : ""}`;
        const last = groups[groups.length - 1];
        if (last && last.gid === gid) {
          last.items.push(item);
        } else {
          groups.push({ gid, sec: item.sec, passage: item.passage, items: [item] });
        }
      });

      groups.forEach((g) => {
        if (g.passage) {
          html += renderPassageGroupHtml(g.sec, g.passage, g.items);
        } else {
          html += `
            <div class="section-block">
              <div class="sec-header">
                <div>
                  <h2 class="sec-title">${esc(g.sec.title)}</h2>
                  <p class="sec-inst">${esc(g.sec.instruction || "")}</p>
                </div>
              </div>
              <div class="q-list">
                ${g.items.map((it) => renderQuestionCard(it.q, it.key, it.flatIndex)).join("")}
              </div>
            </div>`;
        }
      });
    }

    container.innerHTML = html;
    renderPracticeFooter();
    bindQuestionEvents();
    renderJumpBar();
    updateProgressAndScore();
    applyKbFocus(false);
  }

  function renderPassageGroupHtml(sec, p, items) {
    const pParas = (p.paragraphs || [])
      .map(
        (text, idx) =>
          `<div class="para-row"><span class="para-num">¶${idx + 1}</span><span>${esc(text)}</span></div>`
      )
      .join("");
    const pJaParas = (p.paragraphsJa || [])
      .map((t, idx) => `<p style="margin:0 0 8px;"><strong>¶${idx + 1}</strong> ${esc(t)}</p>`)
      .join("");
    const qCards = items.map((it) => renderQuestionCard(it.q, it.key, it.flatIndex)).join("");
    return `
      <div class="section-block">
        <div class="sec-header">
          <div>
            <h2 class="sec-title">${esc(sec.title)}</h2>
            <p class="sec-inst">${esc(sec.instruction || "")}</p>
          </div>
        </div>
        <div class="passage-layout">
          <div class="passage-pane">
            <span class="passage-label">${esc(p.label || p.id || "PASSAGE")}</span>
            ${p.title ? `<h3 class="passage-title-en">${esc(p.title)}</h3>` : ""}
            ${pParas}
            ${
              pJaParas
                ? `<details class="passage-ja-details">
                    <summary>全文和訳を表示</summary>
                    ${p.meta ? `<div class="passage-ja-meta">${esc(p.meta)}</div>` : ""}
                    <div class="passage-ja-body">${pJaParas}</div>
                  </details>`
                : ""
            }
          </div>
          <div class="q-list">${qCards}</div>
        </div>
      </div>`;
  }

  function renderPracticeFooter() {
    const footer = $("practiceFooter");
    if (!state.visibleQuestions.length) {
      footer.innerHTML = "";
      return;
    }

    if (state.chunkSize === 1) {
      const cur = state.focusIndex;
      const total = state.filteredPool.length;
      footer.innerHTML = `
        <div class="focus-nav-bar">
          <button type="button" class="btn" id="btnFocusPrev" ${cur <= 0 ? "disabled" : ""}>← 前の問題</button>
          <span class="focus-counter">${cur + 1} / ${total} 問</span>
          <button type="button" class="btn btn-pink" id="btnFocusNext" ${cur >= total - 1 ? "disabled" : ""}>次の問題 →</button>
        </div>`;
      $("btnFocusPrev").addEventListener("click", () => {
        if (state.focusIndex > 0) {
          state.focusIndex--;
          state.kbIndex = 0;
          renderPractice();
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      });
      $("btnFocusNext").addEventListener("click", () => {
        if (state.focusIndex < total - 1) {
          state.focusIndex++;
          state.kbIndex = 0;
          renderPractice();
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      });
      return;
    }

    // 現在のミニセットが全問解答済みなら達成カードを表示！
    let answered = 0;
    let correct = 0;
    const wrongKeys = [];
    state.visibleQuestions.forEach((v) => {
      const val = state.answers[v.key];
      if (val !== undefined && val !== null && val !== "") {
        answered++;
        if (isCorrectAnswer(v.q, val)) correct++;
        else wrongKeys.push(v.key);
      }
    });

    const total = state.visibleQuestions.length;
    const allDone = total > 0 && answered === total;
    const totalSets = getTotalSets();
    const hasNextSet = !state.shuffleKeys && !state.revengeKeys && state.chunkSize !== "all" && state.setIndex < totalSets - 1;

    if (allDone) {
      const rate = Math.round((correct / total) * 100);
      const cleared = rate >= PASS_RATE;
      const setName = state.revengeKeys
        ? "誤答リベンジ"
        : state.shuffleKeys
        ? "ランダム10問"
        : state.chunkSize === "all"
        ? "このコース"
        : `セット ${state.setIndex + 1}（${total}問）`;

      footer.innerHTML = `
        <div class="set-complete-card">
          <div>
            <h3 class="set-complete-title">${cleared ? "★ " : ""}${esc(setName)} 完了！ ${correct} / ${total}（${rate}%）</h3>
            <p class="set-complete-sub">
              ${cleared ? "ナイスペース！この調子で次のミニセットへ進みましょう。" : `間違えた ${wrongKeys.length} 問を今すぐリベンジすると定着率がぐっと上がります。`}
            </p>
          </div>
          <div class="ctrl-group">
            ${wrongKeys.length ? `<button type="button" class="btn btn-soft" id="btnRevengeWrong">間違えた ${wrongKeys.length}問だけ即リベンジ</button>` : ""}
            ${hasNextSet ? `<button type="button" class="btn btn-pink" id="btnCompleteNextSet">次の${state.chunkSize}問へ進む →</button>` : ""}
            ${state.shuffleKeys ? `<button type="button" class="btn btn-pink" id="btnCompleteShuffleAgain">🎲 もう10問ランダムに挑戦</button>` : ""}
            ${state.revengeKeys ? `<button type="button" class="btn btn-pink" id="btnExitRevenge">元のセットへ戻る</button>` : ""}
          </div>
        </div>`;

      const revBtn = $("btnRevengeWrong");
      if (revBtn) {
        revBtn.addEventListener("click", () => {
          wrongKeys.forEach((k) => {
            delete state.answers[k];
            delete state.revealed[k];
            delete state.reorderDraft[k];
          });
          state.revengeKeys = wrongKeys;
          state.graded = false;
          renderPractice();
          focusFirstUnanswered();
          window.scrollTo({ top: 0, behavior: "smooth" });
        });
      }
      const nextBtn = $("btnCompleteNextSet");
      if (nextBtn) {
        nextBtn.addEventListener("click", () => {
          state.setIndex++;
          state.graded = false;
          renderPractice();
          focusFirstUnanswered();
          window.scrollTo({ top: 0, behavior: "smooth" });
        });
      }
      const shufBtn = $("btnCompleteShuffleAgain");
      if (shufBtn) shufBtn.addEventListener("click", () => startRandom10(true));
      const exitBtn = $("btnExitRevenge");
      if (exitBtn) {
        exitBtn.addEventListener("click", () => {
          state.revengeKeys = null;
          renderPractice();
          window.scrollTo({ top: 0, behavior: "smooth" });
        });
      }
    } else if (hasNextSet) {
      footer.innerHTML = `
        <div style="display:flex; justify-content:flex-end; margin-top:8px;">
          <button type="button" class="btn btn-soft" id="btnFooterNextSet">次の${state.chunkSize}問へ →</button>
        </div>`;
      $("btnFooterNextSet").addEventListener("click", () => {
        state.setIndex++;
        state.graded = false;
        renderPractice();
        focusFirstUnanswered();
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
    } else {
      footer.innerHTML = "";
    }
  }

  function renderQuestionCard(q, key, flatIndex) {
    const userVal = state.answers[key];
    const hasAns = userVal !== undefined && userVal !== null && userVal !== "";
    const showExp =
      state.graded ||
      ((state.practiceMode === "immediate" || state.practiceMode === "review") &&
        !!state.revealed[key]);
    const ok = hasAns && isCorrectAnswer(q, userVal);
    const flagged = !!state.flagged[key];
    const stars = q.stars ? "★".repeat(q.stars) + "☆".repeat(Math.max(0, 3 - q.stars)) : "";
    const seasonLabel =
      q.season === "jan" ? "1月模試" : q.season === "nov" ? "11月基礎" : q.season === "adv" ? "高2発展" : "";

    let resultPill = "";
    if (showExp && hasAns) {
      resultPill = ok
        ? `<span class="result-pill ok">◎ 正解</span>`
        : `<span class="result-pill ng">✕ 不正解</span>`;
    }

    const isMcq = q.options && q.options.length > 0;
    let bodyHtml = "";
    if (isMcq) {
      bodyHtml = `<div class="opts-grid">${q.options
        .map((opt, idx) => {
          const num = idx + 1;
          const isSelected = Number(userVal) === num;
          const isCorrectOpt = num === q.answer;
          const cls = ["opt-btn"];
          let mark = "";
          if (showExp) {
            if (isCorrectOpt) {
              cls.push("is-correct");
              mark = "◎ 正解";
            } else if (isSelected) {
              cls.push("is-wrong");
              mark = "✕";
            }
          } else if (isSelected) {
            cls.push("is-selected");
          }
          return `<button type="button" class="${cls.join(" ")}" data-qkey="${esc(key)}" data-opt="${num}">
            <span class="opt-num">${num}</span>
            <span class="opt-text">${esc(opt)}</span>
            ${mark ? `<span class="opt-mark">${mark}</span>` : ""}
          </button>`;
        })
        .join("")}</div>`;
    } else {
      const words = parseReorderWords(q);
      if (words) {
        const draft = state.reorderDraft[key] || [];
        const usedSet = new Set(draft);
        const trayHtml = draft.length
          ? draft
              .map(
                (wIdx, pos) =>
                  `<button type="button" class="word-chip is-placed js-reorder-remove" data-qkey="${esc(key)}" data-pos="${pos}">${esc(words[wIdx])}</button>`
              )
              .join("")
          : `<span class="reorder-placeholder">下の単語タイルを順番にタップして並べかえ（直接入力も可）</span>`;

        const poolHtml = words
          .map(
            (w, wIdx) =>
              `<button type="button" class="word-chip ${usedSet.has(wIdx) ? "is-used" : ""} js-reorder-add" data-qkey="${esc(key)}" data-widx="${wIdx}">${esc(w)}</button>`
          )
          .join("");

        const draftText = draft.length ? draft.map((i) => words[i]).join(" ") : (userVal || "");
        bodyHtml = `
          <div class="reorder-builder no-print">
            <div class="reorder-answer-tray">${trayHtml}</div>
            <div class="reorder-pool">${poolHtml}</div>
          </div>
          <div class="input-answer-row">
            <input type="text" class="js-input-ans" data-qkey="${esc(key)}" value="${esc(draftText)}" placeholder="単語をタップ、またはキーボード入力して Enter…" />
            <button type="button" class="btn btn-sm btn-ghost js-reorder-undo" data-qkey="${esc(key)}">1語戻す</button>
            <button type="button" class="btn btn-sm btn-ghost js-reorder-reset" data-qkey="${esc(key)}">やり直し</button>
            <button type="button" class="btn btn-pink js-check-input" data-qkey="${esc(key)}">解答確定</button>
          </div>`;
      } else {
        bodyHtml = `<div class="input-answer-row">
          <input type="text" class="js-input-ans" data-qkey="${esc(key)}" value="${esc(userVal || "")}" placeholder="英文または語句を入力して Enter…" />
          <button type="button" class="btn btn-pink js-check-input" data-qkey="${esc(key)}">解答確定</button>
        </div>`;
      }
    }

    const expHtml = showExp ? renderExplanation(q, key, flatIndex) : "";
    const cardStateCls = showExp && hasAns ? (ok ? "is-correct" : "is-wrong") : "";

    return `
      <article class="q-card ${cardStateCls}" id="card_${flatIndex}" data-flat="${flatIndex}" data-qkey="${esc(key)}">
        <div class="q-head">
          <div class="q-head-left">
            <span class="q-num-badge">Q${q.qNum ?? flatIndex + 1}</span>
            ${q.unit ? `<span class="q-unit-tag">${esc(q.unit)}</span>` : ""}
            ${seasonLabel ? `<span class="q-unit-tag">${esc(seasonLabel)}</span>` : ""}
            ${stars ? `<span class="q-stars" title="難易度">${stars}</span>` : ""}
            ${q.classRate != null ? `<span class="class-rate-pill" title="${esc(q.classDetail || "クラス正答率")}">クラス正答率 ${Math.round(q.classRate)}%</span>` : ""}
            ${resultPill}
          </div>
          <div class="q-head-right no-print">
            <button type="button" class="btn btn-sm js-speak" data-qkey="${esc(key)}" ${showExp ? "" : "disabled"} title="${showExp ? "完成文を読み上げ（0.9倍速）" : "解答後に有効になります"}">
              🔊 読上げ
            </button>
            <button type="button" class="star-btn ${flagged ? "is-flagged" : ""} js-flag" data-qkey="${esc(key)}" title="要復習マーク">
              ${flagged ? "★" : "☆"}
            </button>
          </div>
        </div>
        ${q.situation ? `<div class="q-situation">${esc(q.situation)}</div>` : ""}
        <p class="q-stem ${q.isDialogue ? "is-dialogue" : ""}">${esc(q.stem)}</p>
        ${bodyHtml}
        ${expHtml}
      </article>`;
  }

  function renderExplanation(q, key, flatIndex) {
    const notes = Array.isArray(q.optionNotes) ? q.optionNotes : [];
    const notesHtml = notes.length
      ? `<ul class="opt-notes-list">${notes
          .map((n) => {
            const isOk = String(n).includes("正解");
            return `<li class="${isOk ? "is-correct-note" : ""}">${esc(n)}</li>`;
          })
          .join("")}</ul>`
      : "";

    const scriptHtml = q.script
      ? `<details class="script-details">
          <summary>放送スクリプト・和訳を表示</summary>
          <div class="script-body">${esc(q.script)}</div>
          ${q.scriptJa ? `<div class="exp-ja" style="margin-top:6px;">${esc(q.scriptJa)}</div>` : ""}
        </details>`
      : "";

    const hasNext =
      state.chunkSize === 1
        ? state.focusIndex < state.filteredPool.length - 1
        : flatIndex < state.visibleQuestions.length - 1;

    return `
      <div class="exp-panel">
        ${scriptHtml}
        <div class="exp-row">
          <span class="exp-label">正解</span>
          <div style="font-weight:900; color:var(--pink-dark);">${esc(getAnswerLabel(q))}</div>
        </div>
        ${q.keyPoint ? `<div class="exp-row"><span class="exp-label">ポイント</span><div class="exp-text">${esc(q.keyPoint)}</div></div>` : ""}
        ${q.translation ? `<div class="exp-row"><span class="exp-label">全訳</span><div class="exp-ja">${esc(q.translation)}</div></div>` : ""}
        ${q.explanation ? `<div class="exp-row"><span class="exp-label">解説</span><div class="exp-text">${esc(q.explanation)}</div></div>` : ""}
        ${notesHtml ? `<div class="exp-row"><span class="exp-label">選択肢</span><div>${notesHtml}</div></div>` : ""}
        ${q.etymology ? `<div class="exp-row"><span class="exp-label">語源</span><div class="etym-box">${esc(q.etymology)}</div></div>` : ""}
        <div class="exp-actions no-print">
          <button type="button" class="btn btn-sm js-speak" data-qkey="${esc(key)}">🔊 完成文を聴く</button>
          ${hasNext ? `<button type="button" class="btn btn-sm btn-pink js-next-q" data-flat="${flatIndex}">次の問題へ → (Enter)</button>` : ""}
        </div>
      </div>`;
  }

  function bindQuestionEvents() {
    document.querySelectorAll(".opt-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        selectAnswer(btn.dataset.qkey, Number(btn.dataset.opt));
      });
    });

    // 語順整序タイル
    document.querySelectorAll(".js-reorder-add").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.qkey;
        const wIdx = Number(btn.dataset.widx);
        const cur = state.reorderDraft[key] ? state.reorderDraft[key].slice() : [];
        if (!cur.includes(wIdx)) cur.push(wIdx);
        state.reorderDraft[key] = cur;
        const idx = state.visibleQuestions.findIndex((v) => v.key === key);
        if (idx >= 0) state.kbIndex = idx;
        renderPractice();
      });
    });

    document.querySelectorAll(".js-reorder-remove").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.qkey;
        const pos = Number(btn.dataset.pos);
        const cur = state.reorderDraft[key] ? state.reorderDraft[key].slice() : [];
        cur.splice(pos, 1);
        state.reorderDraft[key] = cur;
        renderPractice();
      });
    });

    document.querySelectorAll(".js-reorder-undo").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.qkey;
        const cur = state.reorderDraft[key] ? state.reorderDraft[key].slice() : [];
        cur.pop();
        state.reorderDraft[key] = cur;
        renderPractice();
      });
    });

    document.querySelectorAll(".js-reorder-reset").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.qkey;
        state.reorderDraft[key] = [];
        const inp = document.querySelector(`.js-input-ans[data-qkey="${CSS.escape(key)}"]`);
        if (inp) inp.value = "";
        renderPractice();
      });
    });

    document.querySelectorAll(".js-check-input").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.qkey;
        const inp = document.querySelector(`.js-input-ans[data-qkey="${CSS.escape(key)}"]`);
        if (inp && inp.value.trim()) selectAnswer(key, inp.value.trim());
      });
    });

    document.querySelectorAll(".js-input-ans").forEach((inp) => {
      inp.addEventListener("keydown", (e) => {
        if (e.key === "Enter") {
          e.preventDefault();
          if (inp.value.trim()) selectAnswer(inp.dataset.qkey, inp.value.trim());
        }
      });
    });

    document.querySelectorAll(".js-flag").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.qkey;
        if (state.flagged[key]) delete state.flagged[key];
        else state.flagged[key] = true;
        persistUserAttempts();
        renderPractice();
      });
    });

    document.querySelectorAll(".js-speak").forEach((btn) => {
      btn.addEventListener("click", () => {
        const item = state.visibleQuestions.find((v) => v.key === btn.dataset.qkey);
        if (!item) return;
        speakEnglish(fillBlankSentence(item.q));
      });
    });

    document.querySelectorAll(".js-next-q").forEach((btn) => {
      btn.addEventListener("click", () => goNextQuestion());
    });

    document.querySelectorAll(".q-card").forEach((card) => {
      card.addEventListener("click", (e) => {
        if (e.target.closest("button, input, a, summary")) return;
        state.kbIndex = Number(card.dataset.flat || 0);
        applyKbFocus(false);
      });
    });
  }

  function goNextQuestion() {
    if (state.chunkSize === 1) {
      if (state.focusIndex < state.filteredPool.length - 1) {
        state.focusIndex++;
        state.kbIndex = 0;
        renderPractice();
        window.scrollTo({ top: 0, behavior: "smooth" });
      }
      return;
    }
    if (state.kbIndex < state.visibleQuestions.length - 1) {
      state.kbIndex++;
      applyKbFocus(true);
    }
  }

  function selectAnswer(key, value) {
    const wasAnswered =
      state.answers[key] !== undefined &&
      state.answers[key] !== null &&
      state.answers[key] !== "";

    state.answers[key] = value;
    const isImmediate = state.practiceMode === "immediate" || state.practiceMode === "review";
    if (isImmediate) {
      state.revealed[key] = true;
    }

    const idx = state.visibleQuestions.findIndex((v) => v.key === key);
    if (idx >= 0) {
      state.kbIndex = idx;
      const item = state.visibleQuestions[idx];
      if (!wasAnswered) {
        const today = todayStr();
        if (state.daily.date !== today) {
          state.daily = { date: today, count: 0, streak: 0, bestStreak: 0 };
        }
        state.daily.count++;
        if (isCorrectAnswer(item.q, value)) {
          state.daily.streak++;
          state.daily.bestStreak = Math.max(state.daily.bestStreak, state.daily.streak);
        } else {
          state.daily.streak = 0;
        }
      }
    }

    saveCurrentAttempt();
    renderPractice();

    // まとめて解説モードのときだけ即次問へ自動移動（即座に解説モードでは解説を読めるようその場に留まる）
    if (!isImmediate && idx >= 0) {
      if (state.chunkSize === 1 && state.focusIndex < state.filteredPool.length - 1) {
        state.focusIndex++;
        state.kbIndex = 0;
        renderPractice();
      } else if (idx < state.visibleQuestions.length - 1) {
        state.kbIndex = idx + 1;
        applyKbFocus(true);
      }
    }
  }

  function renderJumpBar() {
    const bar = $("jumpBar");
    if (state.chunkSize === 1) {
      // 1問集中モードでは前後10問のウィンドウだけ表示
      const total = state.filteredPool.length;
      const winStart = Math.floor(state.focusIndex / 10) * 10;
      const winEnd = Math.min(total, winStart + 10);
      const btns = [];
      for (let i = winStart; i < winEnd; i++) {
        const v = state.filteredPool[i];
        const val = state.answers[v.key];
        const hasAns = val !== undefined && val !== null && val !== "";
        const showExp =
          state.graded ||
          ((state.practiceMode === "immediate" || state.practiceMode === "review") &&
            !!state.revealed[v.key]);
        const cls = ["jump-btn"];
        if (showExp && hasAns) cls.push(isCorrectAnswer(v.q, val) ? "is-correct" : "is-wrong");
        else if (hasAns) cls.push("is-answered");
        if (i === state.focusIndex) cls.push("is-kb-focus");
        btns.push(`<button type="button" class="${cls.join(" ")}" data-focus-jump="${i}">${v.q.qNum ?? i + 1}</button>`);
      }
      bar.innerHTML = btns.join("");
      bar.querySelectorAll(".jump-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          state.focusIndex = Number(btn.dataset.focusJump);
          state.kbIndex = 0;
          renderPractice();
        });
      });
      return;
    }

    bar.innerHTML = state.visibleQuestions
      .map((v, i) => {
        const val = state.answers[v.key];
        const hasAns = val !== undefined && val !== null && val !== "";
        const showExp =
          state.graded ||
          ((state.practiceMode === "immediate" || state.practiceMode === "review") &&
            !!state.revealed[v.key]);
        const cls = ["jump-btn"];
        if (showExp && hasAns) {
          cls.push(isCorrectAnswer(v.q, val) ? "is-correct" : "is-wrong");
        } else if (hasAns) {
          cls.push("is-answered");
        }
        if (i === state.kbIndex) cls.push("is-kb-focus");
        return `<button type="button" class="${cls.join(" ")}" data-jump="${i}">${v.q.qNum ?? i + 1}</button>`;
      })
      .join("");

    bar.querySelectorAll(".jump-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.kbIndex = Number(btn.dataset.jump);
        applyKbFocus(true);
      });
    });
  }

  function applyKbFocus(scroll = false) {
    document.querySelectorAll(".q-card").forEach((c) => c.classList.remove("is-kb-active"));
    if (state.chunkSize !== 1) {
      document.querySelectorAll(".jump-btn").forEach((b) => b.classList.remove("is-kb-focus"));
    }
    const card = $(`card_${state.kbIndex}`);
    if (card) {
      card.classList.add("is-kb-active");
      if (scroll) card.scrollIntoView({ behavior: "smooth", block: "center" });
    }
    if (state.chunkSize !== 1) {
      const jbtn = document.querySelector(`.jump-btn[data-jump="${state.kbIndex}"]`);
      if (jbtn) jbtn.classList.add("is-kb-focus");
    }
  }

  function focusFirstUnanswered() {
    const idx = state.visibleQuestions.findIndex(
      (v) => state.answers[v.key] === undefined || state.answers[v.key] === ""
    );
    state.kbIndex = idx >= 0 ? idx : 0;
    applyKbFocus(false);
  }

  function updateProgressAndScore() {
    const targetList = state.chunkSize === 1 ? state.filteredPool : state.visibleQuestions;
    const total = targetList.length;
    let answered = 0;
    let correct = 0;
    const wrongKeys = [];
    targetList.forEach((v) => {
      const val = state.answers[v.key];
      if (val !== undefined && val !== null && val !== "") {
        answered++;
        if (isCorrectAnswer(v.q, val)) correct++;
        else wrongKeys.push(v.key);
      }
    });
    const pct = total ? Math.round((answered / total) * 100) : 0;
    $("progressFill").style.width = `${pct}%`;
    const sliceLabel =
      state.chunkSize === 1 || state.chunkSize === "all"
        ? `${answered} / ${total}（${pct}%）`
        : `このセット ${answered} / ${total}（${pct}%）`;
    $("progressText").textContent = sliceLabel;

    // コース全体進捗（ミニセット表示時）
    const exam = state.examCache.get(state.currentExamId);
    const totalExamQ = exam ? exam.totalQuestions : total;
    const bankPill = $("totalBankProgress");
    if (totalExamQ > total) {
      const totalAns = Object.keys(state.answers).filter((k) => state.answers[k] !== "").length;
      bankPill.hidden = false;
      bankPill.textContent = `コース全体 ${totalAns}/${totalExamQ}`;
    } else {
      bankPill.hidden = true;
    }

    // 連続正解 & 今日の達成数
    const streakPill = $("streakPill");
    if (state.daily.streak >= 2) {
      streakPill.hidden = false;
      streakPill.textContent = `🔥 ${state.daily.streak}連続正解`;
    } else {
      streakPill.hidden = true;
    }
    const todayPill = $("todayPill");
    if (state.daily.count > 0) {
      todayPill.hidden = false;
      todayPill.textContent = `今日 ${state.daily.count}問`;
    } else {
      todayPill.hidden = true;
    }

    const banner = $("scoreBanner");
    const actionsEl = $("scoreActions");
    if (state.graded && total > 0) {
      const rate = Math.round((correct / total) * 100);
      const passed = rate >= PASS_RATE;
      banner.hidden = false;
      $("scoreNum").textContent = `${correct} / ${total}`;
      $("scorePct").textContent = `(${rate}%)`;
      $("scorePassBadge").hidden = !passed;
      $("scoreDetail").textContent = passed
        ? `合格ライン（${PASS_RATE}%）をクリアしました！`
        : `あと ${Math.max(0, Math.ceil((total * PASS_RATE) / 100) - correct)} 問で合格ライン（${PASS_RATE}%）です。`;
      actionsEl.innerHTML = wrongKeys.length
        ? `<button type="button" class="btn btn-sm btn-soft" id="btnBannerRevenge">誤答 ${wrongKeys.length}問だけ即リベンジ</button>`
        : "";
      const rev = $("btnBannerRevenge");
      if (rev) {
        rev.addEventListener("click", () => {
          wrongKeys.forEach((k) => {
            delete state.answers[k];
            delete state.revealed[k];
            delete state.reorderDraft[k];
          });
          state.revengeKeys = wrongKeys;
          state.graded = false;
          renderPractice();
          focusFirstUnanswered();
        });
      }
    } else {
      banner.hidden = true;
      actionsEl.innerHTML = "";
    }
  }

  function saveCurrentAttempt() {
    if (!state.user || !state.currentExamId) return;
    const exam = state.examCache.get(state.currentExamId);
    const allItems = flattenExamQuestions(exam);
    const total = allItems.length || (exam ? exam.totalQuestions : 0);
    let correct = 0;
    let answered = 0;
    allItems.forEach((v) => {
      const val = state.answers[v.key];
      if (val !== undefined && val !== null && val !== "") {
        answered++;
        if (isCorrectAnswer(v.q, val)) correct++;
      }
    });
    const rate = total ? Math.round((correct / total) * 100) : 0;
    const passed = (state.graded && total > 0 && rate >= PASS_RATE) || !!state.passedStages[state.currentExamId];
    if (passed) state.passedStages[state.currentExamId] = true;

    const record = {
      examId: state.currentExamId,
      examTitle: exam?.title || state.currentExamId,
      answers: state.answers,
      revealed: state.revealed,
      graded: state.graded,
      answered,
      correct,
      total,
      rate,
      passed,
      elapsedSec: state.elapsedSec,
      updatedAt: new Date().toISOString()
    };

    state.attempts[state.currentExamId] = record;
    persistUserAttempts();

    if (state.firebaseReady && state.db && !state.user.isDemo) {
      state.db
        .collection("users")
        .doc(state.user.uid)
        .set(
          {
            uid: state.user.uid,
            email: state.user.email,
            displayName: state.user.displayName || state.user.email,
            lastActiveAt: record.updatedAt
          },
          { merge: true }
        )
        .catch(() => {});
      state.db
        .collection("users")
        .doc(state.user.uid)
        .collection("attempts")
        .doc(state.currentExamId)
        .set(record, { merge: true })
        .catch((e) => console.warn("Firestore save skipped:", e));
    }
  }

  // =========================================================================
  // タイマー
  // =========================================================================
  function toggleTimer() {
    if (state.timerId) {
      stopTimer();
    } else {
      state.timerId = setInterval(() => {
        state.elapsedSec++;
        $("timerVal").textContent = fmtTime(state.elapsedSec);
      }, 1000);
      $("btnTimerToggle").textContent = "一時停止";
    }
  }

  function stopTimer() {
    if (state.timerId) {
      clearInterval(state.timerId);
      state.timerId = null;
    }
    const btn = $("btnTimerToggle");
    if (btn) btn.textContent = "開始";
  }

  // =========================================================================
  // Web Speech API 読み上げ（en-US 0.9x）
  // =========================================================================
  function speakEnglish(text) {
    if (!("speechSynthesis" in window)) {
      alert("お使いのブラウザは音声読み上げに対応していません。");
      return;
    }
    window.speechSynthesis.cancel();
    const uttr = new SpeechSynthesisUtterance(text);
    uttr.lang = "en-US";
    uttr.rate = 0.9;
    window.speechSynthesis.speak(uttr);
  }

  // =========================================================================
  // 解説内の英単語ドラッグ選択 → Weblio 検索ポップアップ
  // =========================================================================
  function setupWeblioPopup() {
    const popup = $("weblioPopup");
    document.addEventListener("mouseup", () => {
      const sel = window.getSelection();
      if (!sel || sel.isCollapsed) {
        popup.hidden = true;
        return;
      }
      const node = sel.anchorNode;
      const el = node && node.nodeType === 3 ? node.parentElement : node;
      if (!el || !el.closest(".exp-panel")) {
        popup.hidden = true;
        return;
      }
      const word = sel.toString().trim().replace(/^[^A-Za-z-]+|[^A-Za-z-]+$/g, "");
      if (!word || !/^[A-Za-z][A-Za-z\s'-]{0,36}$/.test(word)) {
        popup.hidden = true;
        return;
      }
      const range = sel.getRangeAt(0);
      const rect = range.getBoundingClientRect();
      popup.textContent = `📖『${word}』を Weblio で検索 ↗`;
      popup.href = `https://ejje.weblio.jp/content/${encodeURIComponent(word)}`;
      popup.style.left = `${Math.min(window.innerWidth - 240, Math.max(8, rect.left))}px`;
      popup.style.top = `${Math.max(8, rect.top - 40)}px`;
      popup.hidden = false;
    });

    document.addEventListener("mousedown", (e) => {
      if (!e.target.closest("#weblioPopup")) popup.hidden = true;
    });
  }

  // =========================================================================
  // キーボード操作（1〜4 / テンキー / Enter / ↑↓←→）
  // =========================================================================
  function setupKeyboard() {
    document.addEventListener("keydown", (e) => {
      if (state.currentView !== "practice") return;
      const tag = (e.target && e.target.tagName) || "";
      if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
      if (!state.visibleQuestions.length) return;

      let digit = null;
      if (/^[1-4]$/.test(e.key)) digit = Number(e.key);
      else if (/^Numpad[1-4]$/.test(e.code)) digit = Number(e.code.replace("Numpad", ""));

      if (digit !== null) {
        const cur = state.visibleQuestions[state.kbIndex];
        if (cur && cur.q.options && cur.q.options.length >= digit) {
          e.preventDefault();
          selectAnswer(cur.key, digit);
        }
        return;
      }

      if (e.key === "Enter" || e.key === "ArrowRight") {
        e.preventDefault();
        goNextQuestion();
      } else if (e.key === "ArrowLeft" && state.chunkSize === 1) {
        e.preventDefault();
        if (state.focusIndex > 0) {
          state.focusIndex--;
          state.kbIndex = 0;
          renderPractice();
        }
      } else if (e.key === "ArrowDown") {
        e.preventDefault();
        goNextQuestion();
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        if (state.chunkSize === 1) {
          if (state.focusIndex > 0) {
            state.focusIndex--;
            state.kbIndex = 0;
            renderPractice();
          }
        } else {
          state.kbIndex = Math.max(0, state.kbIndex - 1);
          applyKbFocus(true);
        }
      }
    });
  }

  // =========================================================================
  // 演習履歴モーダル
  // =========================================================================
  function openHistoryModal() {
    const body = $("historyModalBody");
    const list = Object.values(state.attempts).sort((a, b) =>
      (b.updatedAt || "").localeCompare(a.updatedAt || "")
    );
    if (!list.length) {
      body.innerHTML = `<p style="color:var(--muted); font-size:13px;">まだ演習履歴がありません。</p>`;
    } else {
      body.innerHTML = `<div class="table-scroll"><table class="data-table">
        <thead><tr><th>セット</th><th>正答率</th><th>時間</th><th>更新日時</th><th>操作</th></tr></thead>
        <tbody>${list
          .map(
            (r) => `<tr>
          <td>${esc(r.examTitle || r.examId)}</td>
          <td>${r.correct}/${r.total} (${r.rate}%)${r.passed ? ' <span class="pass-star">★合格</span>' : ""}</td>
          <td>${fmtTime(r.elapsedSec || 0)}</td>
          <td>${fmtDate(r.updatedAt)}</td>
          <td><button class="btn btn-sm btn-soft js-resume" data-exam-id="${esc(r.examId)}">開く</button></td>
        </tr>`
          )
          .join("")}</tbody></table></div>`;
      body.querySelectorAll(".js-resume").forEach((btn) => {
        btn.addEventListener("click", async () => {
          $("historyModal").hidden = true;
          await openExam(btn.dataset.examId);
          showView("practice");
        });
      });
    }
    $("historyModal").hidden = false;
  }

  // =========================================================================
  // 管理者ダッシュボード
  // =========================================================================
  async function loadAllUsersForAdmin() {
    if (state.firebaseReady && state.db && !state.user?.isDemo) {
      try {
        const snap = await state.db.collection("users").get();
        const users = [];
        for (const doc of snap.docs) {
          const u = doc.data();
          const aSnap = await state.db
            .collection("users")
            .doc(doc.id)
            .collection("attempts")
            .get();
          const attempts = [];
          aSnap.forEach((ad) => attempts.push(ad.data()));
          users.push({
            uid: doc.id,
            email: u.email || doc.id,
            displayName: u.displayName || u.email || doc.id,
            attempts
          });
        }
        $("adminDataSourceNote").textContent = "データソース：Firestore クラウド同期";
        return users;
      } catch (e) {
        console.warn("Firestore admin fetch fallback:", e);
      }
    }

    $("adminDataSourceNote").textContent =
      "データソース：ローカル保存モード（Firebase接続後に全生徒の履歴を自動集計します）";
    const store = getLocalStateStore();
    const users = Object.values(store).map((b) => ({
      uid: b.uid,
      email: b.email || "local@example.ac.jp",
      displayName: b.displayName || b.email || "ローカルユーザー",
      attempts: Object.values(b.attempts || {})
    }));
    if (!users.length) {
      users.push({
        uid: "demo_sample",
        email: "demo-student@example.ac.jp",
        displayName: "山田 太郎（サンプル）",
        attempts: []
      });
    }
    return users;
  }

  let cachedAdminUsers = [];

  async function openAdminDashboard() {
    showView("admin");
    cachedAdminUsers = await loadAllUsersForAdmin();
    renderAdminDashboard();
  }

  function renderAdminDashboard() {
    const now = Date.now();
    const day7 = 7 * 24 * 60 * 60 * 1000;
    const period = $("adminPeriod").value;
    const q = ($("adminSearch").value || "").trim().toLowerCase();
    const sort = $("adminSort").value;

    let totalAttempts = 0;
    let totalCorrect = 0;
    let totalQ = 0;
    let totalSec = 0;
    let active7 = 0;
    const byExam = new Map();

    const rows = cachedAdminUsers.map((u) => {
      const atts = (u.attempts || []).filter((a) => {
        if (period === "all") return true;
        const t = new Date(a.updatedAt || 0).getTime();
        return now - t <= Number(period) * 86400000;
      });
      const count = atts.length;
      const cSum = atts.reduce((s, a) => s + (a.correct || 0), 0);
      const tSum = atts.reduce((s, a) => s + (a.total || 0), 0);
      const secSum = atts.reduce((s, a) => s + (a.elapsedSec || 0), 0);
      const last = atts.reduce((m, a) => ((a.updatedAt || "") > m ? a.updatedAt : m), "");
      const avg = tSum ? Math.round((cSum / tSum) * 100) : 0;

      if (last && now - new Date(last).getTime() <= day7) active7++;
      totalAttempts += count;
      totalCorrect += cSum;
      totalQ += tSum;
      totalSec += secSum;

      atts.forEach((a) => {
        const label = a.examTitle || a.examId || "その他";
        byExam.set(label, (byExam.get(label) || 0) + 1);
      });

      return { ...u, count, avg, secSum, last, filteredAttempts: atts };
    });

    const overallRate = totalQ ? Math.round((totalCorrect / totalQ) * 100) : 0;
    $("kpiUsers").textContent = `${cachedAdminUsers.length}人`;
    $("kpiActive7").textContent = `${active7}人`;
    $("kpiAttempts").textContent = `${totalAttempts}回`;
    $("kpiAvgRate").textContent = `平均正答率: ${totalQ ? overallRate + "%" : "--%"}`;
    $("kpiTime").textContent = `${Math.round(totalSec / 60)}分`;

    const maxBar = Math.max(1, ...byExam.values());
    const barsEl = $("adminLevelBars");
    if (!byExam.size) {
      barsEl.innerHTML = `<p style="font-size:12.5px; color:var(--muted); margin:0;">まだ演習データがありません。</p>`;
    } else {
      barsEl.innerHTML = [...byExam.entries()]
        .sort((a, b) => b[1] - a[1])
        .map(
          ([label, cnt]) => `
        <div class="bar-row">
          <div style="overflow:hidden; text-overflow:ellipsis; white-space:nowrap;" title="${esc(label)}">${esc(label)}</div>
          <div class="bar-track"><div class="bar-fill" style="width:${Math.round((cnt / maxBar) * 100)}%"></div></div>
          <div style="font-family:var(--font-num); font-weight:700; text-align:right;">${cnt}回</div>
        </div>`
        )
        .join("");
    }

    let filtered = rows.filter(
      (r) =>
        !q ||
        r.email.toLowerCase().includes(q) ||
        (r.displayName || "").toLowerCase().includes(q)
    );
    if (sort === "attemptsDesc") filtered.sort((a, b) => b.count - a.count);
    else if (sort === "rateDesc") filtered.sort((a, b) => b.avg - a.avg);
    else if (sort === "timeDesc") filtered.sort((a, b) => b.secSum - a.secSum);
    else filtered.sort((a, b) => (b.last || "").localeCompare(a.last || ""));

    const tbody = $("adminUserTbody");
    tbody.innerHTML = filtered
      .map(
        (r) => `<tr>
      <td><strong>${esc(r.displayName)}</strong><br><span style="font-size:11.5px; color:var(--muted);">${esc(r.email)}</span></td>
      <td>${r.count}回</td>
      <td>${r.count ? r.avg + "%" : "--"}</td>
      <td>${Math.round(r.secSum / 60)}分</td>
      <td>${fmtDate(r.last)}</td>
      <td><button class="btn btn-sm js-user-detail" data-uid="${esc(r.uid)}">詳細</button></td>
    </tr>`
      )
      .join("");

    tbody.querySelectorAll(".js-user-detail").forEach((btn) => {
      btn.addEventListener("click", () => {
        const u = rows.find((x) => x.uid === btn.dataset.uid);
        if (!u) return;
        $("userDetailTitle").textContent = `${u.displayName}（${u.email}）`;
        $("userDetailBody").innerHTML = u.filteredAttempts.length
          ? `<div class="table-scroll"><table class="data-table">
              <thead><tr><th>セット</th><th>正答数</th><th>正答率</th><th>時間</th><th>更新</th></tr></thead>
              <tbody>${u.filteredAttempts
                .map(
                  (a) => `<tr>
                <td>${esc(a.examTitle || a.examId)}</td>
                <td>${a.correct}/${a.total}</td>
                <td>${a.rate}%${a.passed ? ' <span class="pass-star">★合格</span>' : ""}</td>
                <td>${fmtTime(a.elapsedSec || 0)}</td>
                <td>${fmtDate(a.updatedAt)}</td>
              </tr>`
                )
                .join("")}</tbody></table></div>`
          : `<p style="color:var(--muted); font-size:13px;">対象期間の履歴はありません。</p>`;
        $("userDetailModal").hidden = false;
      });
    });
  }

  function exportAdminCsv() {
    const header = ["ユーザー名", "メールアドレス", "セット", "正答数", "問題数", "正答率(%)", "合格", "学習時間(秒)", "最終更新"];
    const lines = [header.map((h) => `"${h}"`).join(",")];
    cachedAdminUsers.forEach((u) => {
      (u.attempts || []).forEach((a) => {
        const cols = [
          u.displayName || "",
          u.email || "",
          a.examTitle || a.examId || "",
          a.correct ?? 0,
          a.total ?? 0,
          a.rate ?? 0,
          a.passed ? "合格" : "未達",
          a.elapsedSec ?? 0,
          fmtDate(a.updatedAt)
        ];
        lines.push(cols.map((c) => `"${String(c).replace(/"/g, '""')}"`).join(","));
      });
    });
    const bom = "\uFEFF";
    const blob = new Blob([bom + lines.join("\r\n")], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `repegra_usage_${new Date().toISOString().slice(0, 10)}.csv`;
    a.click();
    URL.revokeObjectURL(url);
  }

  function openAdminsModal() {
    renderAdminsList();
    $("adminsModal").hidden = false;
  }

  function renderAdminsList() {
    const primaries = getPrimaryAdmins();
    const list = $("adminsList");
    const items = [
      ...primaries.map((e) => ({ email: e, primary: true })),
      ...state.admins
        .filter((e) => !primaries.includes(e.toLowerCase()))
        .map((e) => ({ email: e, primary: false }))
    ];
    list.innerHTML = items
      .map(
        (it) => `<div class="admin-list-item">
      <span>${esc(it.email)} ${it.primary ? '<span class="result-pill ok">主管理者</span>' : '<span class="q-unit-tag">管理者</span>'}</span>
      ${it.primary ? '<span style="font-size:11px; color:var(--muted);">解除不可</span>' : `<button class="btn btn-sm btn-danger js-rm-admin" data-email="${esc(it.email)}">解除</button>`}
    </div>`
      )
      .join("");

    list.querySelectorAll(".js-rm-admin").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const email = btn.dataset.email;
        state.admins = state.admins.filter((e) => e.toLowerCase() !== email.toLowerCase());
        saveLocalAdmins(state.admins);
        if (state.firebaseReady && state.db) {
          state.db.collection("config").doc("admins").set({ emails: state.admins }, { merge: true }).catch(() => {});
        }
        renderAdminsList();
      });
    });
  }

  // =========================================================================
  // ピル同期
  // =========================================================================
  function syncTopModePills() {
    document.querySelectorAll("#viewTop .mode-seg").forEach((b) => {
      b.classList.toggle("is-active", b.dataset.mode === state.topMode);
    });
  }

  function syncSkillPills() {
    $("skillReading").classList.toggle("is-active", state.skill === "reading");
    $("skillListening").classList.toggle("is-active", state.skill === "listening");
  }

  function syncPracticeModePills() {
    document.querySelectorAll("[data-pmode]").forEach((b) => {
      b.classList.toggle("is-active", b.dataset.pmode === state.practiceMode);
    });
  }

  function syncChunkPills() {
    document.querySelectorAll("[data-chunk]").forEach((b) => {
      const val = b.dataset.chunk === "all" ? "all" : Number(b.dataset.chunk);
      b.classList.toggle("is-active", val === state.chunkSize);
    });
  }

  // =========================================================================
  // イベント配線
  // =========================================================================
  function bindGlobalEvents() {
    // Auth
    $("btnGoogleLogin").addEventListener("click", async () => {
      if (state.firebaseReady && state.auth) {
        const provider = new window.firebase.auth.GoogleAuthProvider();
        try {
          await state.auth.signInWithPopup(provider);
        } catch (e) {
          alert("ログインに失敗しました: " + (e.message || e));
        }
      } else {
        const u = { uid: "local_student", email: "student@example.ac.jp", displayName: "生徒デモ", isDemo: true, isDemoAdmin: false };
        localStorage.setItem(STORAGE_KEY_LOCAL_USER, JSON.stringify(u));
        onSignedIn(u);
      }
    });

    $("btnDemoStudent").addEventListener("click", () => {
      const u = { uid: "local_student", email: "student@example.ac.jp", displayName: "生徒デモ", isDemo: true, isDemoAdmin: false };
      localStorage.setItem(STORAGE_KEY_LOCAL_USER, JSON.stringify(u));
      onSignedIn(u);
    });

    $("btnDemoAdmin").addEventListener("click", () => {
      const u = { uid: "local_admin", email: "admin@example.ac.jp", displayName: "教員デモ（管理者）", isDemo: true, isDemoAdmin: true };
      localStorage.setItem(STORAGE_KEY_LOCAL_USER, JSON.stringify(u));
      onSignedIn(u);
    });

    // Header
    $("brandHomeBtn").addEventListener("click", () => {
      if (state.user) {
        stopTimer();
        renderTopView();
        showView("top");
      }
    });
    $("btnBackTop").addEventListener("click", () => {
      stopTimer();
      renderTopView();
      showView("top");
    });
    $("btnAdminDash").addEventListener("click", openAdminDashboard);
    $("btnTeacherMode").addEventListener("click", () => {
      state.teacherModeAllOpen = !state.teacherModeAllOpen;
      updateHeader();
      if (state.currentView === "practice") renderStageBar();
    });
    $("btnHistory").addEventListener("click", openHistoryModal);
    $("btnPrint").addEventListener("click", () => window.print());
    $("btnLogout").addEventListener("click", async () => {
      stopTimer();
      localStorage.removeItem(STORAGE_KEY_LOCAL_USER);
      if (state.firebaseReady && state.auth) {
        await state.auth.signOut();
      }
      state.user = null;
      state.isAdmin = false;
      showView("auth");
    });

    // Top mode toggle & Quick Launch
    document.querySelectorAll("#viewTop .mode-seg").forEach((b) => {
      b.addEventListener("click", () => {
        state.topMode = b.dataset.mode;
        syncTopModePills();
      });
    });

    $("btnQuickJan10").addEventListener("click", async () => {
      state.skill = "reading";
      state.practiceMode = state.topMode;
      syncSkillPills();
      syncPracticeModePills();
      await openExam("repegra_insight_twins", {
        seasonFilter: "jan",
        chunkSize: 10,
        shuffle10: true
      });
      showView("practice");
    });

    $("btnQuickResume").addEventListener("click", async () => {
      state.skill = "reading";
      state.practiceMode = state.topMode;
      syncSkillPills();
      syncPracticeModePills();
      const firstUnpassed =
        JAN_CURATED_STEPS.find((s) => !state.passedStages[s.examId]) || JAN_CURATED_STEPS[0];
      await openExam(firstUnpassed.examId, { chunkSize: 10 });
      showView("practice");
    });

    // Practice controls
    $("skillReading").addEventListener("click", () => {
      state.skill = "reading";
      syncSkillPills();
      openExam(state.currentExamId);
    });
    $("skillListening").addEventListener("click", () => {
      state.skill = "listening";
      syncSkillPills();
      openExam(state.currentExamId);
    });
    $("examSelect").addEventListener("change", (e) => openExam(e.target.value));
    $("sectionFilter").addEventListener("change", (e) => {
      state.currentSectionFilter = e.target.value;
      state.shuffleKeys = null;
      state.revengeKeys = null;
      state.setIndex = 0;
      state.focusIndex = 0;
      state.graded = false;
      renderPractice();
      focusFirstUnanswered();
    });
    $("seasonFilter").addEventListener("change", (e) => {
      state.seasonFilter = e.target.value;
      state.shuffleKeys = null;
      state.revengeKeys = null;
      state.setIndex = 0;
      state.focusIndex = 0;
      state.graded = false;
      renderPractice();
      focusFirstUnanswered();
    });
    $("starsFilter").addEventListener("change", (e) => {
      state.starsFilter = e.target.value;
      state.shuffleKeys = null;
      state.revengeKeys = null;
      state.setIndex = 0;
      state.focusIndex = 0;
      state.graded = false;
      renderPractice();
      focusFirstUnanswered();
    });
    $("statusFilter").addEventListener("change", (e) => {
      state.statusFilter = e.target.value;
      state.shuffleKeys = null;
      state.revengeKeys = null;
      state.setIndex = 0;
      state.focusIndex = 0;
      state.graded = false;
      renderPractice();
      focusFirstUnanswered();
    });

    document.querySelectorAll("[data-pmode]").forEach((b) => {
      b.addEventListener("click", () => {
        state.practiceMode = b.dataset.pmode;
        state.setIndex = 0;
        state.focusIndex = 0;
        syncPracticeModePills();
        renderPractice();
        focusFirstUnanswered();
      });
    });

    document.querySelectorAll("[data-chunk]").forEach((b) => {
      b.addEventListener("click", () => {
        state.chunkSize = b.dataset.chunk === "all" ? "all" : Number(b.dataset.chunk);
        state.setIndex = 0;
        state.focusIndex = 0;
        state.graded = false;
        syncChunkPills();
        renderPractice();
        focusFirstUnanswered();
      });
    });

    $("btnShuffle10").addEventListener("click", () => startRandom10(true));
    $("btnResetOrder").addEventListener("click", () => {
      state.shuffleKeys = null;
      state.revengeKeys = null;
      state.setIndex = 0;
      state.focusIndex = 0;
      state.graded = false;
      renderPractice();
      focusFirstUnanswered();
    });

    // Mini-set navigator
    $("btnPrevSet").addEventListener("click", () => {
      if (state.setIndex > 0) {
        state.setIndex--;
        state.graded = false;
        renderPractice();
        focusFirstUnanswered();
        window.scrollTo({ top: 0, behavior: "smooth" });
      }
    });
    $("btnNextSet").addEventListener("click", () => {
      if (state.setIndex < getTotalSets() - 1) {
        state.setIndex++;
        state.graded = false;
        renderPractice();
        focusFirstUnanswered();
        window.scrollTo({ top: 0, behavior: "smooth" });
      }
    });
    $("setSelect").addEventListener("change", (e) => {
      state.setIndex = Number(e.target.value || 0);
      state.graded = false;
      renderPractice();
      focusFirstUnanswered();
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
    $("btnJumpUnfinishedSet").addEventListener("click", () => jumpToFirstUnfinishedSet(true));

    $("btnTimerToggle").addEventListener("click", toggleTimer);
    $("btnTimerReset").addEventListener("click", () => {
      stopTimer();
      state.elapsedSec = 0;
      $("timerVal").textContent = "00:00";
    });
    $("btnGrade").addEventListener("click", () => {
      state.graded = true;
      state.visibleQuestions.forEach((v) => (state.revealed[v.key] = true));
      saveCurrentAttempt();
      renderStageBar();
      renderPractice();
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
    $("btnClear").addEventListener("click", () => {
      const msg =
        state.chunkSize === "all"
          ? "このコースの解答をすべてクリアしますか？"
          : "表示中のミニセットの解答をクリアしますか？";
      if (!confirm(msg)) return;
      if (state.chunkSize === "all") {
        state.answers = {};
        state.revealed = {};
        state.reorderDraft = {};
      } else {
        state.visibleQuestions.forEach((v) => {
          delete state.answers[v.key];
          delete state.revealed[v.key];
          delete state.reorderDraft[v.key];
        });
      }
      state.graded = false;
      saveCurrentAttempt();
      renderPractice();
      focusFirstUnanswered();
    });

    // Admin
    $("btnExportCsv").addEventListener("click", exportAdminCsv);
    $("btnOpenAdminsModal").addEventListener("click", openAdminsModal);
    $("adminSearch").addEventListener("input", renderAdminDashboard);
    $("adminPeriod").addEventListener("change", renderAdminDashboard);
    $("adminSort").addEventListener("change", renderAdminDashboard);
    $("btnAddAdmin").addEventListener("click", () => {
      const email = ($("newAdminEmail").value || "").trim().toLowerCase();
      if (!email || !email.includes("@")) {
        alert("有効なメールアドレスを入力してください。");
        return;
      }
      if (!state.admins.map((e) => e.toLowerCase()).includes(email)) {
        state.admins.push(email);
        saveLocalAdmins(state.admins);
        if (state.firebaseReady && state.db) {
          state.db.collection("config").doc("admins").set({ emails: state.admins }, { merge: true }).catch(() => {});
        }
      }
      $("newAdminEmail").value = "";
      renderAdminsList();
    });

    // Modals close
    document.querySelectorAll("[data-close]").forEach((b) => {
      b.addEventListener("click", () => {
        $(b.dataset.close).hidden = true;
      });
    });
    document.querySelectorAll(".modal-backdrop").forEach((m) => {
      m.addEventListener("click", (e) => {
        if (e.target === m) m.hidden = true;
      });
    });
  }

  // 起動
  document.addEventListener("DOMContentLoaded", () => {
    bindGlobalEvents();
    setupKeyboard();
    setupWeblioPopup();
    initFirebase();
  });
})();
