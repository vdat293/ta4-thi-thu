import json
import os

with open('english_quiz_70_questions_with_answers.json', encoding='utf-8') as f:
    quiz_data = json.load(f)

json_data_str = json.dumps(quiz_data, ensure_ascii=False)

html_content = f'''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Đề Thi Tiếng Anh TA4 - 70 Câu Trắc Nghiệm (Thang Điểm 6.00)</title>
  
  <!-- Google Fonts & FontAwesome -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>

  <style>
    :root {{
      --bg-body: #f8fafc;
      --bg-paper: #ffffff;
      --bg-secondary: #f1f5f9;
      --text-main: #0f172a;
      --text-muted: #64748b;
      --text-sub: #334155;
      --border-color: #cbd5e1;
      --border-light: #e2e8f0;
      --accent: #2563eb;
      --accent-hover: #1d4ed8;
      --accent-light: #eff6ff;
      --success: #059669;
      --success-bg: #ecfdf5;
      --danger: #dc2626;
      --danger-bg: #fef2f2;
      --warning: #d97706;
      --warning-bg: #fffbeb;
      --shadow-sm: 0 1px 3px rgba(0,0,0,0.08);
      --shadow-md: 0 4px 12px rgba(0,0,0,0.06);
      --shadow-lg: 0 10px 25px rgba(0,0,0,0.1);
      --radius: 12px;
      --font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
    }}

    [data-theme="dark"] {{
      --bg-body: #0f172a;
      --bg-paper: #1e293b;
      --bg-secondary: #0f172a;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --text-sub: #cbd5e1;
      --border-color: #334155;
      --border-light: #1e293b;
      --accent: #3b82f6;
      --accent-hover: #60a5fa;
      --accent-light: rgba(59, 130, 246, 0.15);
      --success: #10b981;
      --success-bg: rgba(16, 185, 129, 0.15);
      --danger: #ef4444;
      --danger-bg: rgba(239, 68, 68, 0.15);
      --shadow-md: 0 4px 12px rgba(0,0,0,0.3);
      --shadow-lg: 0 10px 25px rgba(0,0,0,0.4);
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      transition: background-color 0.2s ease, border-color 0.2s ease, color 0.2s ease;
    }}

    body {{
      font-family: var(--font-family);
      background-color: var(--bg-body);
      color: var(--text-main);
      line-height: 1.6;
      padding-bottom: 4rem;
    }}

    /* Sticky Top Bar */
    .top-bar {{
      position: sticky;
      top: 0;
      z-index: 100;
      background: var(--bg-paper);
      border-bottom: 2px solid var(--border-color);
      box-shadow: var(--shadow-sm);
      backdrop-filter: blur(10px);
    }}

    .top-bar-content {{
      max-width: 960px;
      margin: 0 auto;
      padding: 0.75rem 1.25rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
      flex-wrap: wrap;
    }}

    .brand-title {{
      font-weight: 800;
      font-size: 1.1rem;
      color: var(--accent);
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }}

    .nav-parts {{
      display: flex;
      gap: 0.4rem;
    }}

    .btn-part-jump {{
      padding: 0.35rem 0.7rem;
      border-radius: 6px;
      border: 1px solid var(--border-color);
      background: var(--bg-secondary);
      color: var(--text-sub);
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      text-decoration: none;
    }}

    .btn-part-jump:hover {{
      background: var(--accent-light);
      border-color: var(--accent);
      color: var(--accent);
    }}

    .top-actions {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .progress-counter {{
      font-size: 0.85rem;
      font-weight: 700;
      color: var(--text-muted);
      background: var(--bg-secondary);
      padding: 0.4rem 0.8rem;
      border-radius: 20px;
      border: 1px solid var(--border-color);
    }}

    .timer-badge {{
      font-size: 0.95rem;
      font-weight: 800;
      color: var(--accent);
      font-family: monospace;
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }}

    .btn-action {{
      padding: 0.5rem 1rem;
      border-radius: 8px;
      border: none;
      font-weight: 700;
      font-size: 0.85rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.4rem;
      font-family: inherit;
    }}

    .btn-submit {{
      background: linear-gradient(135deg, var(--accent), var(--accent-hover));
      color: white;
      box-shadow: 0 3px 10px rgba(37, 99, 235, 0.3);
    }}

    .btn-submit:hover {{
      transform: translateY(-1px);
      box-shadow: 0 5px 15px rgba(37, 99, 235, 0.4);
    }}

    .btn-toggle-answers {{
      background: var(--bg-secondary);
      color: var(--text-main);
      border: 1px solid var(--border-color);
    }}

    .btn-icon-only {{
      width: 36px;
      height: 36px;
      border-radius: 8px;
      border: 1px solid var(--border-color);
      background: var(--bg-secondary);
      color: var(--text-main);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    /* Main Paper Container */
    .paper-container {{
      max-width: 960px;
      margin: 1.5rem auto;
      padding: 0 1rem;
    }}

    .exam-paper {{
      background: var(--bg-paper);
      border: 1px solid var(--border-color);
      border-radius: var(--radius);
      box-shadow: var(--shadow-md);
      padding: 2.5rem 2rem;
    }}

    @media (max-width: 600px) {{
      .exam-paper {{
        padding: 1.25rem 1rem;
      }}
    }}

    /* Paper Header */
    .paper-header {{
      text-align: center;
      border-bottom: 2px solid var(--border-color);
      padding-bottom: 1.5rem;
      margin-bottom: 2rem;
    }}

    .school-title {{
      font-size: 0.85rem;
      font-weight: 700;
      letter-spacing: 0.05em;
      color: var(--text-muted);
      text-transform: uppercase;
    }}

    .paper-title {{
      font-size: 1.6rem;
      font-weight: 800;
      margin: 0.4rem 0;
      color: var(--text-main);
    }}

    .paper-meta {{
      display: flex;
      justify-content: center;
      gap: 1.5rem;
      font-size: 0.88rem;
      color: var(--text-muted);
      margin-top: 0.5rem;
      flex-wrap: wrap;
    }}

    /* Part Sections */
    .part-section {{
      margin-bottom: 2.5rem;
      scroll-margin-top: 5rem;
    }}

    .part-title-card {{
      background: var(--bg-secondary);
      border-left: 4px solid var(--accent);
      padding: 0.8rem 1.2rem;
      border-radius: 0 8px 8px 0;
      margin-bottom: 1.5rem;
    }}

    .part-title-card h2 {{
      font-size: 1.15rem;
      font-weight: 800;
      color: var(--text-main);
    }}

    .part-title-card p {{
      font-size: 0.85rem;
      color: var(--text-muted);
    }}

    /* Reading Passage Box */
    .reading-passage-box {{
      background: var(--accent-light);
      border: 1px solid var(--accent);
      border-radius: var(--radius);
      padding: 1.5rem;
      margin-bottom: 1.5rem;
      position: relative;
    }}

    .reading-passage-header {{
      font-size: 0.95rem;
      font-weight: 800;
      color: var(--accent);
      margin-bottom: 0.75rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
      border-bottom: 1px solid rgba(37, 99, 235, 0.2);
      padding-bottom: 0.5rem;
    }}

    .reading-passage-body {{
      font-size: 0.95rem;
      line-height: 1.8;
      color: var(--text-main);
      white-space: pre-line;
    }}

    /* Questions Stream */
    .question-block {{
      margin-bottom: 1.75rem;
      padding-bottom: 1.5rem;
      border-bottom: 1px dashed var(--border-color);
    }}

    .question-block:last-child {{
      border-bottom: none;
    }}

    .question-title {{
      font-size: 1rem;
      font-weight: 700;
      color: var(--text-main);
      margin-bottom: 0.75rem;
      display: flex;
      gap: 0.5rem;
    }}

    .q-number {{
      color: var(--accent);
      font-weight: 800;
      flex-shrink: 0;
    }}

    .options-grid {{
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
      margin-left: 1.5rem;
    }}

    @media (max-width: 600px) {{
      .options-grid {{
        margin-left: 0;
      }}
    }}

    .option-label {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
      background: var(--bg-body);
      border: 1.5px solid var(--border-color);
      border-radius: 8px;
      padding: 0.65rem 1rem;
      cursor: pointer;
      font-size: 0.92rem;
      color: var(--text-sub);
    }}

    .option-label:hover {{
      background: var(--bg-secondary);
      border-color: var(--accent);
      color: var(--text-main);
    }}

    .option-label input[type="radio"] {{
      appearance: none;
      width: 18px;
      height: 18px;
      border: 2px solid var(--border-color);
      border-radius: 50%;
      outline: none;
      display: grid;
      place-content: center;
      flex-shrink: 0;
    }}

    .option-label input[type="radio"]::before {{
      content: "";
      width: 10px;
      height: 10px;
      border-radius: 50%;
      transform: scale(0);
      transition: 120ms transform ease-in-out;
      background-color: var(--accent);
    }}

    .option-label input[type="radio"]:checked {{
      border-color: var(--accent);
    }}

    .option-label input[type="radio"]:checked::before {{
      transform: scale(1);
    }}

    .option-label.selected {{
      border-color: var(--accent);
      background: var(--accent-light);
      color: var(--text-main);
      font-weight: 600;
    }}

    /* Answer Review Mode Styling */
    .option-label.is-correct {{
      border-color: var(--success) !important;
      background: var(--success-bg) !important;
      color: var(--success) !important;
      font-weight: 700;
    }}

    .option-label.is-wrong {{
      border-color: var(--danger) !important;
      background: var(--danger-bg) !important;
      color: var(--danger) !important;
    }}

    .answer-note {{
      display: none;
      margin-top: 0.6rem;
      margin-left: 1.5rem;
      padding: 0.55rem 0.9rem;
      border-radius: 8px;
      background: var(--success-bg);
      border: 1px solid var(--success);
      color: var(--success);
      font-size: 0.88rem;
      font-weight: 700;
    }}

    .answer-note.active {{
      display: block;
    }}

    .answer-note.note-wrong {{
      background: var(--danger-bg);
      border-color: var(--danger);
      color: var(--danger);
    }}

    /* Bottom Submit Bar */
    .bottom-submit-area {{
      margin-top: 2rem;
      padding-top: 2rem;
      border-top: 2px solid var(--border-color);
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 1rem;
    }}

    .btn-submit-large {{
      padding: 0.85rem 2.5rem;
      font-size: 1.1rem;
      font-weight: 800;
      border-radius: 30px;
      border: none;
      background: linear-gradient(135deg, var(--accent), var(--accent-hover));
      color: white;
      cursor: pointer;
      box-shadow: 0 4px 15px rgba(37, 99, 235, 0.35);
    }}

    .btn-submit-large:hover {{
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(37, 99, 235, 0.45);
    }}

    /* Result Banner / Modal */
    .result-card {{
      display: none;
      background: var(--bg-paper);
      border: 2.5px solid var(--accent);
      border-radius: var(--radius);
      padding: 1.75rem 2rem;
      margin-bottom: 2rem;
      box-shadow: var(--shadow-lg);
      text-align: center;
    }}

    .result-card.active {{
      display: block;
      animation: slideDown 0.3s ease;
    }}

    .result-score-big {{
      font-size: 3.2rem;
      font-weight: 800;
      color: var(--accent);
      margin: 0.4rem 0;
      font-family: monospace;
    }}

    .part-score-table {{
      width: 100%;
      max-width: 600px;
      margin: 1.2rem auto;
      border-collapse: collapse;
      font-size: 0.9rem;
      text-align: left;
    }}

    .part-score-table th, .part-score-table td {{
      padding: 0.6rem 0.9rem;
      border-bottom: 1px solid var(--border-color);
    }}

    .part-score-table th {{
      background: var(--bg-secondary);
      color: var(--text-muted);
      font-weight: 700;
    }}

    @keyframes slideDown {{
      from {{ opacity: 0; transform: translateY(-10px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
  </style>
</head>
<body>

  <!-- Top Sticky Navigation & Controls -->
  <div class="top-bar">
    <div class="top-bar-content">
      <div class="brand-title">
        <i class="fa-solid fa-file-signature"></i> TA4 EXAM (THANG ĐIỂM 6.00)
      </div>

      <div class="nav-parts">
        <a href="#part1" class="btn-part-jump">Part 1 (3.0đ)</a>
        <a href="#part2" class="btn-part-jump">Part 2 (1.0đ)</a>
        <a href="#part3" class="btn-part-jump">Part 3 (1.0đ)</a>
        <a href="#part4" class="btn-part-jump">Part 4 (1.0đ)</a>
      </div>

      <div class="top-actions">
        <div class="progress-counter" id="progress-counter">Đã làm: 0/70</div>
        <div class="timer-badge" id="timer-badge"><i class="fa-regular fa-clock"></i> 60:00</div>
        <button class="btn-action btn-toggle-answers" id="btn-toggle-mode" title="Bật/Tắt chế độ hiện đáp án ngay">
          <i class="fa-solid fa-eye"></i> Đáp án: Tắt
        </button>
        <button class="btn-action btn-submit" id="btn-top-submit">
          <i class="fa-solid fa-paper-plane"></i> Nộp Bài
        </button>
        <button class="btn-icon-only" id="btn-theme" title="Chế độ sáng/tối">
          <i class="fa-solid fa-moon"></i>
        </button>
      </div>
    </div>
  </div>

  <!-- Main Paper Container -->
  <div class="paper-container">
    
    <!-- Result Summary (Shows after submission) -->
    <div class="result-card" id="result-card">
      <h2 style="font-size: 1.4rem; font-weight: 800; color: var(--text-main);"><i class="fa-solid fa-trophy" style="color: #f59e0b;"></i> KẾT QUẢ BÀI THI CHÍNH THỨC</h2>
      
      <div class="result-score-big" id="result-score">0.00 / 6.00</div>
      <p id="result-rating" style="font-size: 1.1rem; color: var(--text-main); font-weight: 700;">Xếp loại: Chưa đạt</p>
      
      <!-- Detailed Part Score Breakdown -->
      <table class="part-score-table">
        <thead>
          <tr>
            <th>Cấu trúc phần thi</th>
            <th>Số câu đúng</th>
            <th>Điểm số</th>
          </tr>
        </thead>
        <tbody id="part-breakdown-rows">
          <!-- Populated by JS -->
        </tbody>
      </table>

      <div style="margin-top: 1.25rem; display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap;">
        <button class="btn-action btn-submit" onclick="reviewAnswers()"><i class="fa-solid fa-magnifying-glass"></i> Xem Lại Chi Tiết 70 Câu Đúng/Sai</button>
        <button class="btn-action btn-toggle-answers" onclick="resetExam()"><i class="fa-solid fa-rotate-right"></i> Làm Lại Bài Thi</button>
      </div>
    </div>

    <div class="exam-paper">
      <!-- Paper Header -->
      <div class="paper-header">
        <div class="school-title">BỘ MÔN TIẾNG ANH - TRƯỜNG ĐẠI HỌC BÌNH DƯƠNG</div>
        <h1 class="paper-title">ĐỀ THI VÀ ÔN TẬP TIẾNG ANH TA4</h1>
        <div class="paper-meta">
          <span><i class="fa-solid fa-list-check"></i> Tổng số câu: 70 câu</span>
          <span><i class="fa-solid fa-award"></i> Tổng điểm bài thi: <strong>6.00 Điểm</strong></span>
          <span><i class="fa-regular fa-clock"></i> Thời gian: 60 phút</span>
        </div>
      </div>

      <!-- QUESTIONS CONTAINER (PART 1 TO PART 4) -->
      <div id="paper-body">
        <!-- Rendered by JavaScript -->
      </div>

      <!-- Bottom Submit Action -->
      <div class="bottom-submit-area">
        <p style="color: var(--text-muted); font-size: 0.9rem;">Vui lòng kiểm tra kỹ các đáp án trước khi bấm nộp bài.</p>
        <button class="btn-submit-large" id="btn-bottom-submit">
          <i class="fa-solid fa-paper-plane"></i> NỘP BÀI THI (XEM ĐIỂM / 6.00)
        </button>
      </div>

    </div>
  </div>

  <!-- Embedded JSON Data -->
  <script id="quiz-data" type="application/json">
    {json_data_str}
  </script>

  <!-- Application Logic -->
  <script>
    let rawData = null;
    let allQuestions = [];
    let userAnswers = {{}}; // {{ qId: selectedOpt }}
    let showInstantAnswers = false;
    let isSubmitted = false;
    let timerSeconds = 60 * 60;
    let timerInterval = null;
    let isDarkTheme = false;

    function init() {{
      const scriptTag = document.getElementById('quiz-data');
      try {{
        rawData = JSON.parse(scriptTag.textContent);
        parseData();
      }} catch(e) {{
        fetch('english_quiz_70_questions_with_answers.json')
          .then(r => r.json())
          .then(data => {{
            rawData = data;
            parseData();
          }});
      }}
    }}

    function parseData() {{
      allQuestions = [];

      if (rawData.part_1) {{
        rawData.part_1.forEach(q => {{
          allQuestions.push({{
            ...q,
            partKey: 'part_1',
            partName: 'PART 1: GRAMMAR & VOCABULARY (3.00 ĐIỂM)',
            partDesc: 'Chọn đáp án đúng nhất (A, B, C) cho 40 câu trắc nghiệm ngữ pháp & từ vựng (0.075đ / câu):',
            readingText: null
          }});
        }});
      }}

      if (rawData.part_2_reading) {{
        const text = rawData.part_2_reading.reading_text;
        rawData.part_2_reading.questions.forEach(q => {{
          allQuestions.push({{
            ...q,
            partKey: 'part_2_reading',
            partName: 'PART 2: READING COMPREHENSION 1 (1.00 ĐIỂM)',
            partDesc: 'Đọc đoạn văn sau và trả lời 10 câu hỏi (0.10đ / câu):',
            readingText: text
          }});
        }});
      }}

      if (rawData.part_3_reading) {{
        const text = rawData.part_3_reading.reading_text;
        rawData.part_3_reading.questions.forEach(q => {{
          allQuestions.push({{
            ...q,
            partKey: 'part_3_reading',
            partName: 'PART 3: READING COMPREHENSION 2 (1.00 ĐIỂM)',
            partDesc: 'Đọc đoạn văn sau và chọn đáp án đúng nhất (0.10đ / câu):',
            readingText: text
          }});
        }});
      }}

      if (rawData.part_4_reading_tf) {{
        const text = rawData.part_4_reading_tf.reading_text;
        rawData.part_4_reading_tf.questions.forEach(q => {{
          allQuestions.push({{
            ...q,
            partKey: 'part_4_reading_tf',
            partName: 'PART 4: READING TRUE / FALSE (1.00 ĐIỂM)',
            partDesc: 'Đọc đoạn văn sau và chọn True / False / Not Given (0.10đ / câu):',
            readingText: text
          }});
        }});
      }}

      renderPaper();
      startTimer();
      setupEvents();
    }}

    function renderPaper() {{
      const container = document.getElementById('paper-body');
      container.innerHTML = '';

      // Group questions by Part
      const parts = [
        {{ key: 'part_1', idAnchor: 'part1' }},
        {{ key: 'part_2_reading', idAnchor: 'part2' }},
        {{ key: 'part_3_reading', idAnchor: 'part3' }},
        {{ key: 'part_4_reading_tf', idAnchor: 'part4' }}
      ];

      parts.forEach(p => {{
        const qList = allQuestions.filter(q => q.partKey === p.key);
        if (qList.length === 0) return;

        const partSec = document.createElement('div');
        partSec.className = 'part-section';
        partSec.id = p.idAnchor;

        const firstQ = qList[0];
        
        let html = `
          <div class="part-title-card">
            <h2>${{firstQ.partName}}</h2>
            <p>${{firstQ.partDesc}}</p>
          </div>
        `;

        if (firstQ.readingText) {{
          html += `
            <div class="reading-passage-box">
              <div class="reading-passage-header">
                <i class="fa-solid fa-book-open"></i> BÀI ĐỌC HIỂU (${{firstQ.partName}})
              </div>
              <div class="reading-passage-body">${{firstQ.readingText}}</div>
            </div>
          `;
        }}

        qList.forEach(q => {{
          const cleanedText = q.question.replace(/^Question\s+\d+\.\s*/i, '').replace(/^\d+\.\s*/, '');
          const userSel = userAnswers[q.id];

          let optionsHtml = q.options.map((opt, oIdx) => {{
            const prefix = String.fromCharCode(65 + oIdx);
            const isChecked = userSel === opt;
            
            let labelClass = 'option-label';
            if (isChecked) labelClass += ' selected';

            if (isSubmitted || showInstantAnswers) {{
              if (opt === q.answer) labelClass += ' is-correct';
              else if (isChecked && userSel !== q.answer) labelClass += ' is-wrong';
            }}

            return `
              <label class="${{labelClass}}" onclick="selectOpt(${{q.id}}, '${{escapeQuotes(opt)}}')">
                <input type="radio" name="q_${{q.id}}" ${{isChecked ? 'checked' : ''}} ${{isSubmitted ? 'disabled' : ''}}>
                <span><strong>${{prefix}}.</strong> ${{opt}}</span>
              </label>
            `;
          }}).join('');

          let noteHtml = '';
          if (isSubmitted || showInstantAnswers) {{
            const isRight = userSel === q.answer;
            if (isRight) {{
              noteHtml = `
                <div class="answer-note active">
                  <i class="fa-solid fa-circle-check"></i> Bạn đã chọn ĐÚNG! Đáp án chuẩn: <strong>${{q.answer}}</strong>
                </div>
              `;
            }} else if (userSel) {{
              noteHtml = `
                <div class="answer-note active note-wrong">
                  <i class="fa-solid fa-circle-xmark"></i> Bạn đã chọn CHƯA ĐÚNG! Đáp án đúng là: <strong>${{q.answer}}</strong>
                </div>
              `;
            }} else {{
              noteHtml = `
                <div class="answer-note active note-wrong">
                  <i class="fa-solid fa-triangle-exclamation"></i> BỎ TRỐNG! Đáp án đúng là: <strong>${{q.answer}}</strong>
                </div>
              `;
            }}
          }}

          html += `
            <div class="question-block" id="q-block-${{q.id}}">
              <div class="question-title">
                <span class="q-number">Câu ${{q.id}}.</span>
                <span>${{cleanedText}}</span>
              </div>
              <div class="options-grid">${{optionsHtml}}</div>
              ${{noteHtml}}
            </div>
          `;
        }});

        partSec.innerHTML = html;
        container.appendChild(partSec);
      }});

      updateProgress();
    }}

    function escapeQuotes(str) {{
      return str.replace(/'/g, "\\'").replace(/"/g, '&quot;');
    }}

    function selectOpt(qId, optText) {{
      if (isSubmitted) return;
      userAnswers[qId] = optText;
      updateProgress();
      renderPaper();
    }}

    function updateProgress() {{
      const count = Object.keys(userAnswers).length;
      document.getElementById('progress-counter').textContent = `Đã làm: ${{count}}/70`;
    }}

    function startTimer() {{
      clearInterval(timerInterval);
      timerInterval = setInterval(() => {{
        if (isSubmitted) return;
        timerSeconds--;
        const m = Math.floor(timerSeconds / 60);
        const s = timerSeconds % 60;
        document.getElementById('timer-badge').innerHTML = `<i class="fa-regular fa-clock"></i> ${{m.toString().padStart(2, '0')}}:${{s.toString().padStart(2, '0')}}`;
        if (timerSeconds <= 0) {{
          clearInterval(timerInterval);
          submitExam();
        }}
      }}, 1000);
    }}

    function submitExam() {{
      isSubmitted = true;
      clearInterval(timerInterval);

      // --- Custom Score Formula (Total 6.00 points) ---
      // Part 1: 40 questions = 3.00 pts (0.075 pts per q)
      // Part 2: 10 questions = 1.00 pts (0.100 pts per q)
      // Part 3: 10 questions = 1.00 pts (0.100 pts per q)
      // Part 4: 10 questions = 1.00 pts (0.100 pts per q)

      let p1Correct = 0;
      let p2Correct = 0;
      let p3Correct = 0;
      let p4Correct = 0;

      allQuestions.forEach(q => {{
        const userSel = userAnswers[q.id];
        if (userSel === q.answer) {{
          if (q.partKey === 'part_1') p1Correct++;
          else if (q.partKey === 'part_2_reading') p2Correct++;
          else if (q.partKey === 'part_3_reading') p3Correct++;
          else if (q.partKey === 'part_4_reading_tf') p4Correct++;
        }}
      }});

      const scoreP1 = (p1Correct / 40) * 3.00;
      const scoreP2 = (p2Correct / 10) * 1.00;
      const scoreP3 = (p3Correct / 10) * 1.00;
      const scoreP4 = (p4Correct / 10) * 1.00;

      const totalScore = scoreP1 + scoreP2 + scoreP3 + scoreP4;
      const formattedTotal = totalScore.toFixed(2);

      // Render Result Card
      document.getElementById('result-score').textContent = `${{formattedTotal}} / 6.00`;

      let ratingText = 'Chưa Đạt (Yêu cầu làm lại)';
      if (totalScore >= 5.0) ratingText = 'Xuất Sắc 🏆';
      else if (totalScore >= 4.2) ratingText = 'Giỏi 🌟';
      else if (totalScore >= 3.6) ratingText = 'Khá 👍';
      else if (totalScore >= 3.0) ratingText = 'Đạt (Trung Bình) ✔️';

      document.getElementById('result-rating').textContent = `Xếp loại bài làm: ${{ratingText}}`;

      const breakdownBody = document.getElementById('part-breakdown-rows');
      breakdownBody.innerHTML = `
        <tr>
          <td><strong>Part 1: Grammar & Vocabulary</strong> (40 câu)</td>
          <td>${{p1Correct}} / 40 câu</td>
          <td><strong style="color: var(--accent);">${{scoreP1.toFixed(2)}} / 3.00 đ</strong></td>
        </tr>
        <tr>
          <td><strong>Part 2: Reading 1</strong> (10 câu)</td>
          <td>${{p2Correct}} / 10 câu</td>
          <td><strong style="color: var(--accent);">${{scoreP2.toFixed(2)}} / 1.00 đ</strong></td>
        </tr>
        <tr>
          <td><strong>Part 3: Reading 2</strong> (10 câu)</td>
          <td>${{p3Correct}} / 10 câu</td>
          <td><strong style="color: var(--accent);">${{scoreP3.toFixed(2)}} / 1.00 đ</strong></td>
        </tr>
        <tr>
          <td><strong>Part 4: Reading True/False</strong> (10 câu)</td>
          <td>${{p4Correct}} / 10 câu</td>
          <td><strong style="color: var(--accent);">${{scoreP4.toFixed(2)}} / 1.00 đ</strong></td>
        </tr>
      `;

      const resCard = document.getElementById('result-card');
      resCard.classList.add('active');

      renderPaper();
      scrollToTop();

      if (totalScore >= 4.0 && typeof confetti === 'function') {{
        confetti({{ particleCount: 100, spread: 70, origin: {{ y: 0.6 }} }});
      }}
    }}

    function reviewAnswers() {{
      const firstQBlock = document.getElementById('q-block-1');
      if (firstQBlock) {{
        firstQBlock.scrollIntoView({{ behavior: 'smooth' }});
      }}
    }}

    function resetExam() {{
      if (confirm('Bạn có muốn xóa đáp án và làm lại bài thi từ đầu không?')) {{
        userAnswers = {{}};
        isSubmitted = false;
        showInstantAnswers = false;
        timerSeconds = 60 * 60;
        document.getElementById('result-card').classList.remove('active');
        document.getElementById('btn-toggle-mode').innerHTML = '<i class="fa-solid fa-eye"></i> Đáp án: Tắt';
        renderPaper();
        startTimer();
        scrollToTop();
      }}
    }}

    function scrollToTop() {{
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    function setupEvents() {{
      document.getElementById('btn-top-submit').addEventListener('click', () => {{
        const done = Object.keys(userAnswers).length;
        if (confirm(`Bạn đã làm ${{done}}/70 câu. Bạn có muốn nộp bài thi ngay để xem điểm không?`)) {{
          submitExam();
        }}
      }});

      document.getElementById('btn-bottom-submit').addEventListener('click', () => {{
        const done = Object.keys(userAnswers).length;
        if (confirm(`Bạn đã làm ${{done}}/70 câu. Bạn có muốn nộp bài thi ngay để xem điểm không?`)) {{
          submitExam();
        }}
      }});

      document.getElementById('btn-toggle-mode').addEventListener('click', () => {{
        showInstantAnswers = !showInstantAnswers;
        const btn = document.getElementById('btn-toggle-mode');
        btn.innerHTML = showInstantAnswers 
          ? '<i class="fa-solid fa-eye-slash"></i> Đáp án: BẬT' 
          : '<i class="fa-solid fa-eye"></i> Đáp án: Tắt';
        renderPaper();
      }});

      document.getElementById('btn-theme').addEventListener('click', () => {{
        isDarkTheme = !isDarkTheme;
        if (isDarkTheme) {{
          document.body.setAttribute('data-theme', 'dark');
          document.getElementById('btn-theme').innerHTML = '<i class="fa-solid fa-sun"></i>';
        }} else {{
          document.body.removeAttribute('data-theme');
          document.getElementById('btn-theme').innerHTML = '<i class="fa-solid fa-moon"></i>';
        }}
      }});
    }}

    window.addEventListener('DOMContentLoaded', init);
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Generated updated 6.00 score index.html successfully! Size:", len(html_content))
