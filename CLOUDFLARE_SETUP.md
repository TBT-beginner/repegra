# Cloudflare Workers + D1 接続ガイド（演習HTMLアプリ）

このフォルダの `index.html` は、**単体でブラウザで開けば今すぐ動作（`localStorage` 保存）**します。
将来的に **Cloudflare Workers + D1** に接続すると、全生徒の解答履歴をクラウド保存し、**教員用アカウント**でクラス全員の取組状況をリアルタイムに確認できます。

## 1. D1 データベース作成（Cloudflare）
```bash
npm create cloudflare@latest english-drill-api
cd english-drill-api
npx wrangler d1 create english-drill-db
npx wrangler d1 execute english-drill-db --remote --file=../schema.sql
```
（または `cf` CLI / Wrangler で作成した `database_id` を `wrangler.jsonc` の `d1_databases` に登録します。）

## 2. 必要な API エンドポイント（3本だけ！）
| Method | Path | 役割 | 認証 |
|---|---|---|---|
| `POST` | `/api/login` | `student_code` + パスコードでログインし署名付きトークン返却 | 不要 |
| `POST` | `/api/attempts` | 解答1件を `attempts` テーブルへ INSERT | 生徒・教員 |
| `GET` | `/api/teacher/summary` | `v_student_progress` と苦手単元集計を返却 | **教員のみ** |

## 3. フロントエンド（`index.html`）側の切り替え
`index.html` 先頭付近の1行を書き換えるだけで、**自動的にローカル保存＋Cloudflare D1同期モード**に切り替わります：
```js
const API_BASE = ""; // ← 本番は "https://your-worker.workers.dev" を設定
```

## 4. セキュリティ上の注意（本番公開前）
- パスワード／パスコードは平文保存せず、Workers の Web Crypto API（PBKDF2 など）でソルト付きハッシュ化してください。
- 教員エンドポイント `/api/teacher/*` は必ずサーバー側で `role === 'teacher'` のセッション検証を行ってください（フロント側の表示切替だけにしないこと）。
- 公開ホスティング（Cloudflare Pages / Workers Static Assets）に載せる際は、過去問本文の著作権に配慮し **ログイン必須（クラス内限定）** にしてください。
