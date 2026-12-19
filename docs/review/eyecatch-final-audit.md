# CISSPシリーズ アイキャッチ最終監査

## 結果

- 第001〜070話の70記事に、番号に対応するアイキャッチが各1枚あり、最初の `h2` より前に配置されていることを確認した。画像URL、alt、表示幅600px、元寸法属性は変更していない。
- 70枚すべてを600px相当と320px相当で個別確認した。タイトルと人物の重なりが目立つ25枚は、未加工の元PNGを使って文字配置を修正し、編集者とは別の担当者が両サイズで再確認した。
- 修正対象は第015、024、027、031、032、033、035、038、041、042、045、046、047、051、052、053、054、056、057、064、066、067、068、069、070話。
- すべてWebP、1672×941px、既存ファイル名のまま。新しい絵の生成は行っていない。第001話画像とアイコン2枚は保全した。
- 70枚の最新コンタクトシートと、修正25枚の600px/320px修正前後比較5枚を更新・作成した。

## 検証結果

- `python scripts/validate_revision3.py` — PASS。70記事、振り返り、模試、メタデータ、設問、得点台帳、HTML構造、アイキャッチの配置と対応を確認。
- `python scripts/validate_coverage.py` — PASS。70記事の連続性と2024/2027版の62主要目標マッピングを確認。記事本文の全項目網羅を示す検査ではない。
- `python scripts/validate_datasets.py` — PASS。フィクスチャの件数、参照、時系列、リスク計算などを確認。
- `git diff --check` — PASS。
- 変更した25画像のGitHub raw URL — すべてHTTP 200。
- 画像ファイル — `cissp-001.webp`〜`cissp-070.webp` の70枚が連番で存在し、すべてWebP、1672×941px。
- 変更対象 — `02df185` からの画像差分はレビュー済みの25ファイルのみ。
- 保護対象SHA-256は作業前と一致。
  - `cissp/images/cissp-001.webp`: `1d0ba1c30ff21d6f174453a76d524789a7cba562a0f5a4365031f3872a843ad9`
  - `cissp/icon/icon-maki.webp`: `e9c010e42b25d4c158939443fe8f30e7ec65d4668e53d5ef337afc7c7a88b438`
  - `cissp/icon/icon-navi.webp`: `07a4594202511f3419118875774ef60571fba6f52a5fdc93752eb6ef6f0c618b`

## GitHub反映

- `kotadymo/blog-img` main: `6ee5205` と `14301ae` — 25枚の文字レイアウト改善。
- `kotadymo/cissp-zine` main: `18c65e5` — 進捗CSV、コンタクトシート、比較画像、品質改善レポートを反映。
- 記事HTMLと画像URLは変更していない。既存URLのまま画像を差し替えた。
- 詳細な修正記録は [`eyecatch-quality-improvement.md`](eyecatch-quality-improvement.md)、一覧は [`eyecatch-contact-sheet.webp`](eyecatch-contact-sheet.webp)、進捗は [`../eyecatch-progress.csv`](../eyecatch-progress.csv) を参照。
