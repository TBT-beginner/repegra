-- Cloudflare D1 Schema for English Drill App (Student + Teacher Dashboard)
-- Run with: wrangler d1 execute english-drill-db --file=./schema.sql

CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_code TEXT UNIQUE NOT NULL,       -- 例: "1-1-01" or "teacher-01"
  display_name TEXT NOT NULL,              -- 例: "山田 太郎"
  class_name TEXT NOT NULL DEFAULT '1-1',
  role TEXT NOT NULL CHECK (role IN ('student', 'teacher')),
  pass_hash TEXT NOT NULL,                 -- 本番は Workers Web Crypto でソルト付ハッシュ保存
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS attempts (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL,
  question_id TEXT NOT NULL,               -- questions_data.js の id (例: "q0001")
  track TEXT NOT NULL,                     -- blindspot | jan_past | nov_past | grammar_review
  unit TEXT NOT NULL,
  selected_answer TEXT,
  is_correct INTEGER NOT NULL CHECK (is_correct IN (0, 1)),
  answered_at TEXT NOT NULL DEFAULT (datetime('now')),
  FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX IF NOT EXISTS idx_attempts_user ON attempts(user_id, answered_at DESC);
CREATE INDEX IF NOT EXISTS idx_attempts_question ON attempts(question_id);
CREATE INDEX IF NOT EXISTS idx_attempts_track ON attempts(track, is_correct);

-- 教員ダッシュボード用の集計ビュー例
CREATE VIEW IF NOT EXISTS v_student_progress AS
SELECT
  u.id AS user_id,
  u.student_code,
  u.display_name,
  u.class_name,
  COUNT(a.id) AS total_attempts,
  SUM(a.is_correct) AS total_correct,
  ROUND(100.0 * SUM(a.is_correct) / NULLIF(COUNT(a.id), 0), 1) AS accuracy_pct,
  MAX(a.answered_at) AS last_studied_at
FROM users u
LEFT JOIN attempts a ON a.user_id = u.id
WHERE u.role = 'student'
GROUP BY u.id;
