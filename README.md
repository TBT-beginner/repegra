# repegra — 英語基礎力定着・進研模試対策ドリル

高校1年生〜2年生向けの英文法・語法・整序インタラクティブ演習Webアプリです（Cloudflare Workers + D1 接続準備済）。

## 主な機能
- **全4,001問・9トラック収録**（4択・語順整序・不足分野ミックス・進研模試過去問・Insight類題）
- **4軸フィルタ**：トラック × 難易度（`★☆☆`〜`★★★`） × 解くべき時期（`高1・11月まで` / `高1・冬〜1月模試` / `高2・記述/共テ準備`） × 単元
- **3段解説表示**（①完成文／②正解の根拠／③誤答チェック）＋公式解説抜粋
- **正答率表示**：クラス実データ正答率（集計済63問）＋個人リアルタイム正答率
- **間違えた問題だけリベンジ** モード
- **教員用ダッシュボード**（デモパスコード：`teacher`）：生徒別進捗・盲点21問クリア数・問題別正答率ワースト20・CSV出力

## 使い方
`index.html` をブラウザで開くだけでローカル保存モード（`localStorage`）で動作します。

## 新フォーマット JSON（`data/` ディレクトリ）
ご提示いただいたリーディング／リスニング共通 JSON スキーマに準拠した **全9ファイル＋`manifest.json`＋`listening_template.json`** を収録しています（`export_to_exam_json.py` で再生成・全件バリデーション済）。

- `data/manifest.json` — 全試験・トラック一覧インデックス（計 **4,001問**）
- `data/repegra_blindspot_21.json`（21問）
- `data/repegra_supplement_120.json`（120問）
- `data/repegra_insight_twins.json`（1,200問）
- `data/repegra_reorder_twins.json`（120問）
- `data/shinken_jan_q3_2019_2025.json`（62問）
- `data/shinken_nov_q3_2020_2025.json`（50問）
- `data/repegra_solved_24sessions.json`（491問）
- `data/insight_4c_full.json`（1,634問）
- `data/insight_reorder_full.json`（303問）
- `data/listening_template.json` — リスニング用 JSON テンプレート（`examType: "listening"` / `parts[].audioUrl` / `script` / `scriptJa`）

## Cloudflare Workers + D1 連携
将来的に `schema.sql` と `CLOUDFLARE_SETUP.md` の手順で D1 に接続できます。

> **注意**：本リポジトリ内の市販教材・模試過去問データの取り扱いは、クラス内限定・自習用途（Private運用）に限ってください。
