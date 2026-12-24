/*
 * Firebase / アプリ環境設定ファイル
 * -------------------------------------------------
 * 本番運用時は Firebase コンソールから取得した値を設定してください。
 * apiKey が空（またはプレースホルダー）のままでも、自動的に
 * 「ローカル保存（デモ）モード」として全機能をブラウザ単体で試せます。
 */
window.REPEGRA_CONFIG = {
  appTitle: "repegra｜英語問題演習",
  badgeChar: "英",

  // Firebase Web アプリ設定（Firebase Console → プロジェクト設定 → マイアプリ）
  firebase: {
    apiKey: "",
    authDomain: "",
    projectId: "",
    storageBucket: "",
    messagingSenderId: "",
    appId: ""
  },

  // Googleログインを許可するドメイン（空配列 [] なら全Googleアカウント許可）
  allowedDomains: [],

  // 主管理者メールアドレス（解除不可）
  primaryAdmins: [
    "admin@example.ac.jp"
  ],

  // 合格ライン（%）— 70%以上でステージ合格・次ステージ解放
  passRate: 70,

  // トップ下部の外部リンク集（有効なURLのみ掲載）
  externalLinks: [
    {
      label: "辞書・語彙",
      title: "Weblio 英和・和英辞典",
      desc: "演習後の単語確認・熟語・例文検索に",
      url: "https://ejje.weblio.jp/"
    }
  ]
};
