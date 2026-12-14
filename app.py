from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

HTML_PAGE = """<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>เกมทายใจตัวตึง</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Thai:wght@400;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg-1: #fff7ed;
      --bg-2: #fef3c7;
      --bg-3: #fce7f3;
      --card: #ffffff;
      --text: #1f2937;
      --muted: #6b7280;
      --primary: #f59e0b;
      --primary-dark: #d97706;
      --accent: #ec4899;
      --success: #10b981;
      --danger: #ef4444;
      --border: #f3e8d2;
      --shadow: 0 16px 40px rgba(180, 83, 9, 0.12);
    }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      min-height: 100dvh;
      font-family: "Noto Sans Thai", system-ui, -apple-system, sans-serif;
      color: var(--text);
      background:
        radial-gradient(circle at 15% 15%, var(--bg-2), transparent 45%),
        radial-gradient(circle at 85% 20%, var(--bg-3), transparent 45%),
        linear-gradient(160deg, var(--bg-1), #fffbeb 55%, #fdf2f8);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
    }

    .app {
      width: 100%;
      max-width: 440px;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(10px);
      border: 1px solid var(--border);
      border-radius: 28px;
      box-shadow: var(--shadow);
      padding: 22px 20px 26px;
      position: relative;
      overflow: hidden;
    }

    .topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 14px;
    }

    .badge {
      font-size: 12px;
      font-weight: 700;
      color: var(--primary-dark);
      background: #fef3c7;
      padding: 6px 12px;
      border-radius: 999px;
    }

    .progress-wrap {
      width: 100%;
      height: 8px;
      background: #f3f4f6;
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 20px;
    }

    .progress-bar {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, var(--primary), var(--accent));
      transition: width 0.35s ease;
      border-radius: 999px;
    }

    .step-title {
      margin: 0 0 8px;
      font-size: 22px;
      font-weight: 800;
      line-height: 1.35;
    }

    .step-desc {
      margin: 0 0 18px;
      font-size: 14px;
      color: var(--muted);
      line-height: 1.5;
    }

    .input-box, .search-box {
      width: 100%;
      padding: 14px 16px;
      font-size: 16px;
      font-family: inherit;
      border: 2px solid #e5e7eb;
      border-radius: 16px;
      outline: none;
      background: #fff;
      transition: border-color 0.2s, box-shadow 0.2s;
    }

    .input-box:focus, .search-box:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 4px rgba(245, 158, 11, 0.16);
    }

    .filter-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin: 12px 0 16px;
    }

    .chip {
      border: 1.5px solid #e5e7eb;
      background: #fff;
      color: var(--text);
      padding: 9px 14px;
      border-radius: 999px;
      font-size: 14px;
      font-weight: 600;
      font-family: inherit;
      cursor: pointer;
      transition: all 0.18s ease;
    }

    .chip:active {
      transform: scale(0.97);
    }

    .chip.selected {
      background: #fef3c7;
      border-color: var(--primary);
      color: #92400e;
    }

    .grid-options {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 10px;
      margin-bottom: 16px;
    }

    .color-btn {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 13px 14px;
      border-radius: 16px;
      border: 2px solid #e5e7eb;
      background: #fff;
      font-family: inherit;
      font-size: 15px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.18s ease;
    }

    .color-btn.selected {
      border-color: var(--primary);
      background: #fffbeb;
      transform: translateY(-1px);
    }

    .swatch {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      border: 2px solid rgba(0, 0, 0, 0.12);
      flex-shrink: 0;
    }

    .option-card {
      width: 100%;
      text-align: left;
      padding: 14px 16px;
      border-radius: 16px;
      border: 2px solid #e5e7eb;
      background: #fff;
      font-family: inherit;
      font-size: 15px;
      font-weight: 700;
      cursor: pointer;
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      transition: all 0.18s ease;
    }

    .option-card.selected {
      border-color: var(--accent);
      background: #fdf2f8;
    }

    .btn-primary {
      width: 100%;
      padding: 15px 18px;
      border: none;
      border-radius: 18px;
      background: linear-gradient(135deg, var(--primary), var(--accent));
      color: #fff;
      font-family: inherit;
      font-size: 16px;
      font-weight: 800;
      cursor: pointer;
      box-shadow: 0 10px 24px rgba(236, 72, 153, 0.24);
      transition: transform 0.15s ease, opacity 0.2s ease;
    }

    .btn-primary:active {
      transform: scale(0.98);
    }

    .btn-secondary {
      width: 100%;
      margin-top: 10px;
      padding: 13px 16px;
      border-radius: 16px;
      border: 1.5px solid #e5e7eb;
      background: #fff;
      color: var(--text);
      font-family: inherit;
      font-size: 14px;
      font-weight: 700;
      cursor: pointer;
    }

    .feedback {
      min-height: 24px;
      margin: 10px 0 14px;
      font-size: 14px;
      font-weight: 700;
    }

    .feedback.ok {
      color: var(--success);
    }

    .feedback.err {
      color: var(--danger);
    }

    .final-banner {
      text-align: center;
      padding: 18px 12px;
    }

    .final-emoji {
      font-size: 48px;
      margin-bottom: 10px;
    }

    .final-text {
      font-size: 23px;
      font-weight: 800;
      line-height: 1.45;
      color: #be185d;
      background: linear-gradient(120deg, #fef3c7, #fce7f3);
      padding: 18px 14px;
      border-radius: 20px;
      border: 2px dashed #f472b6;
      margin: 12px 0 18px;
    }

    .summary-box {
      background: #f9fafb;
      border-radius: 16px;
      padding: 14px;
      font-size: 14px;
      line-height: 1.7;
      margin-bottom: 16px;
      text-align: left;
    }
  </style>
</head>
<body>
  <main class="app">
    <div class="topbar">
      <span class="badge" id="stepBadge">ด่านที่ 1 / 4</span>
      <span class="badge" id="scoreBadge">ถูก 0 ข้อ</span>
    </div>
    <div class="progress-wrap">
      <div class="progress-bar" id="progressBar"></div>
    </div>
    <div id="stage"></div>
  </main>

  <script>
    const CANDIDATE_NAMES = ["เฟิร์ส", "ฟลุ๊ค", "โฟกัส", "แฟรงค์", "ฟางฟาง", "ต้า", " fern", "เฟิร์น"].map(s => s.trim());
    const COLOR_CHOICES = [
      { label: "สีแดง", hex: "#ef4444" },
      { label: "สีเหลือง", hex: "#facc15" },
      { label: "สีฟ้า", hex: "#3b82f6" },
      { label: "สีเขียว", hex: "#22c55e" },
      { label: "สีชมพู", hex: "#ec4899" },
      { label: "สีม่วง", hex: "#a855f7" },
    ];
    const FRIEND_CHOICES = ["ฟางฟาง", "ต้า", "มายด์", "เจมส์", "พีท", "พลอย"];
    const FACULTY_CHOICES = ["คณะมนุด", "คณะวิศวะ", "คณะบริหาร", "คณะวิทยา", "คณะนิเทศ"];

    const state = {
      step: 0,
      score: 0,
      guessedName: "",
      pickedColor: "",
      pickedFriends: new Set(),
      pickedFaculty: "",
      feedback: "",
      feedbackType: ""
    };

    const stageEl = document.getElementById("stage");
    const stepBadgeEl = document.getElementById("stepBadge");
    const scoreBadgeEl = document.getElementById("scoreBadge");
    const progressBarEl = document.getElementById("progressBar");

    function setFeedback(msg, type = "") {
      state.feedback = msg;
      state.feedbackType = type;
      const fb = document.getElementById("feedback");
      if (fb) {
        fb.textContent = msg;
        fb.className = "feedback " + type;
      }
    }

    function updateHeader() {
      const totalSteps = 4;
      if (state.step < totalSteps) {
        stepBadgeEl.textContent = `ด่านที่ ${state.step + 1} / ${totalSteps}`;
        progressBarEl.style.width = `${(state.step / totalSteps) * 100}%`;
      } else {
        stepBadgeEl.textContent = "ครบทุกด่านแล้ว!";
        progressBarEl.style.width = "100%";
      }
      scoreBadgeEl.textContent = `ถูก ${state.score} ข้อ`;
    }

    function renderStep0() {
      const filtered = CANDIDATE_NAMES.filter(n =>
        n.toLowerCase().includes(state.guessedName.trim().toLowerCase())
      );

      stageEl.innerHTML = `
        <h1 class="step-title">กรองชื่อแล้วทายว่าฉันชื่ออะไร?</h1>
        <p class="step-desc">พิมพ์เพื่อกรองรายชื่อ หรือเลือกชื่อที่คิดว่าใช่ได้เลย</p>
        <input
          id="nameSearch"
          class="search-box"
          type="text"
          placeholder="พิมพ์กรองชื่อ เช่น เฟ..."
          value="${state.guessedName}"
          autocomplete="off"
        />
        <div class="filter-chips" id="nameChips">
          ${filtered.map(name => `
            <button type="button" class="chip ${state.guessedName === name ? "selected" : ""}" data-name="${name}">
              ${name}
            </button>
          `).join("")}
        </div>
        <div id="feedback" class="feedback ${state.feedbackType}">${state.feedback}</div>
        <button type="button" class="btn-primary" id="nextBtn0">ยืนยันคำตอบ</button>
      `;

      const searchInput = document.getElementById("nameSearch");
      searchInput.addEventListener("input", (e) => {
        state.guessedName = e.target.value;
        renderStep0();
        const el = document.getElementById("nameSearch");
        el.focus();
        el.setSelectionRange(el.value.length, el.value.length);
      });

      document.querySelectorAll("#nameChips .chip").forEach(btn => {
        btn.addEventListener("click", () => {
          state.guessedName = btn.dataset.name;
          setFeedback("", "");
          renderStep0();
        });
      });

      document.getElementById("nextBtn0").addEventListener("click", () => {
        const answer = state.guessedName.trim();
        if (!answer) {
          setFeedback("ลองพิมพ์หรือเลือกชื่อก่อนนะ", "err");
          return;
        }
        if (answer === "เฟิร์ส") {
          state.score += 1;
          state.feedback = "";
          state.step = 1;
          render();
        } else {
          setFeedback("ยังไม่ใช่นะ ลองกรองชื่อดูใหม่อีกที!", "err");
        }
      });
    }

    function renderStep1() {
      stageEl.innerHTML = `
        <h1 class="step-title">ฉันเกิดสีอะไร?</h1>
        <p class="step-desc">เลือกสีวันเกิดของฉันให้ถูกต้อง</p>
        <div class="grid-options">
          ${COLOR_CHOICES.map(c => `
            <button type="button" class="color-btn ${state.pickedColor === c.label ? "selected" : ""}" data-color="${c.label}">
              <span class="swatch" style="background:${c.hex}"></span>
              <span>${c.label}</span>
            </button>
          `).join("")}
        </div>
        <div id="feedback" class="feedback ${state.feedbackType}">${state.feedback}</div>
        <button type="button" class="btn-primary" id="nextBtn1">ไปด่านต่อไป</button>
      `;

      document.querySelectorAll(".color-btn").forEach(btn => {
        btn.addEventListener("click", () => {
          state.pickedColor = btn.dataset.color;
          setFeedback("", "");
          renderStep1();
        });
      });

      document.getElementById("nextBtn1").addEventListener("click", () => {
        if (!state.pickedColor) {
          setFeedback("เลือกสีวันเกิดก่อนนะ", "err");
          return;
        }
        if (state.pickedColor === "สีเหลือง") {
          state.score += 1;
          state.feedback = "";
          state.step = 2;
          render();
        } else {
          setFeedback("ทายผิดสีแล้ว ลองเลือกใหม่นะ!", "err");
        }
      });
    }

    function renderStep2() {
      stageEl.innerHTML = `
        <h1 class="step-title">ฉันมีเพื่อนชื่ออะไรบ้าง?</h1>
        <p class="step-desc">เลือกชื่อเพื่อนให้ครบทุกคนเลย (เลือกได้หลายชื่อ)</p>
        <div class="filter-chips">
          ${FRIEND_CHOICES.map(friend => {
            const active = state.pickedFriends.has(friend);
            return `<button type="button" class="chip ${active ? "selected" : ""}" data-friend="${friend}">${friend}</button>`;
          }).join("")}
        </div>
        <div id="feedback" class="feedback ${state.feedbackType}">${state.feedback}</div>
        <button type="button" class="btn-primary" id="nextBtn2">ยืนยันรายชื่อเพื่อน</button>
      `;

      document.querySelectorAll("[data-friend]").forEach(btn => {
        btn.addEventListener("click", () => {
          const f = btn.dataset.friend;
          if (state.pickedFriends.has(f)) state.pickedFriends.delete(f);
          else state.pickedFriends.add(f);
          setFeedback("", "");
          renderStep2();
        });
      });

      document.getElementById("nextBtn2").addEventListener("click", () => {
        const chosen = Array.from(state.pickedFriends);
        const expected = ["ฟางฟาง", "ต้า"];
        const isExact =
          chosen.length === expected.length &&
          expected.every(x => chosen.includes(x));

        if (isExact) {
          state.score += 1;
          state.feedback = "";
          state.step = 3;
          render();
        } else {
          setFeedback("ยังไม่ตรงนะ ลองเช็กชื่อเพื่อนอีกที!", "err");
        }
      });
    }

    function renderStep3() {
      stageEl.innerHTML = `
        <h1 class="step-title">แฟนฉันอยู่คณะไหน?</h1>
        <p class="step-desc">เลือกคณะที่ถูกต้องเลย</p>
        <div>
          ${FACULTY_CHOICES.map(fac => `
            <button type="button" class="option-card ${state.pickedFaculty === fac ? "selected" : ""}" data-fac="${fac}">
              <span>${fac}</span>
              <span>${state.pickedFaculty === fac ? "✓" : ""}</span>
            </button>
          `).join("")}
        </div>
        <div id="feedback" class="feedback ${state.feedbackType}">${state.feedback}</div>
        <button type="button" class="btn-primary" id="nextBtn3">ดูหน้าสุดท้าย</button>
      `;

      document.querySelectorAll("[data-fac]").forEach(btn => {
        btn.addEventListener("click", () => {
          state.pickedFaculty = btn.dataset.fac;
          setFeedback("", "");
          renderStep3();
        });
      });

      document.getElementById("nextBtn3").addEventListener("click", () => {
        if (!state.pickedFaculty) {
          setFeedback("เลือกคณะก่อนนะ", "err");
          return;
        }
        if (state.pickedFaculty === "คณะมนุด") {
          state.score += 1;
          state.feedback = "";
          state.step = 4;
          fetch("/api/submit", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              name: state.guessedName,
              color: state.pickedColor,
              friends: Array.from(state.pickedFriends),
              faculty: state.pickedFaculty,
              score: state.score
            })
          }).catch(() => {});
          render();
        } else {
          setFeedback("ยังไม่ใช่คณะนี้นะ ลองเลือกใหม่!", "err");
        }
      });
    }

    function renderFinal() {
      stageEl.innerHTML = `
        <div class="final-banner">
          <div class="final-emoji">🎉💛✨</div>
          <div class="final-text">ยินดีต้อนรับสู้โลกของคนคันกีจ้าาาา</div>
          <div class="summary-box">
            <strong>ชื่อ:</strong> ${state.guessedName}<br />
            <strong>สีวันเกิด:</strong> ${state.pickedColor}<br />
            <strong>เพื่อน:</strong> ${Array.from(state.pickedFriends).join(", ")}<br />
            <strong>แฟนอยู่คณะ:</strong> ${state.pickedFaculty}
          </div>
          <button type="button" class="btn-primary" id="shareBtn">คัดลอกข้อความไปอวดเพื่อน</button>
          <button type="button" class="btn-secondary" id="restartBtn">เล่นใหม่อีกครั้ง</button>
          <div id="feedback" class="feedback ${state.feedbackType}">${state.feedback}</div>
        </div>
      `;

      document.getElementById("shareBtn").addEventListener("click", async () => {
        const text = "ยินดีต้อนรับสู้โลกของคนคันกีจ้าาาา";
        try {
          await navigator.clipboard.writeText(text);
          setFeedback("คัดลอกข้อความแล้ว!", "ok");
        } catch {
          setFeedback(text, "ok");
        }
      });

      document.getElementById("restartBtn").addEventListener("click", () => {
        state.step = 0;
        state.score = 0;
        state.guessedName = "";
        state.pickedColor = "";
        state.pickedFriends.clear();
        state.pickedFaculty = "";
        state.feedback = "";
        state.feedbackType = "";
        render();
      });
    }

    function render() {
      updateHeader();
      if (state.step === 0) renderStep0();
      else if (state.step === 1) renderStep1();
      else if (state.step === 2) renderStep2();
      else if (state.step === 3) renderStep3();
      else renderFinal();
    }

    render();
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML_PAGE)


@app.post("/api/submit")
def submit():
    payload = request.get_json(silent=True) or {}
    return jsonify({"status": "ok", "received": payload})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)