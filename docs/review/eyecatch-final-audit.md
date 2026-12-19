# CISSPシリーズ アイキャッチ最終監査

## 結果

- 第001〜070話の70記事に、番号に対応するアイキャッチが各1枚あり、最初の `h2` より前に配置されていることを確認した。画像URL、alt、表示幅600px、元寸法属性は変更していない。
- 70枚すべてを600px相当と320px相当で確認した。従来の25枚に加え、最終ラウンドで第011、017、018、020、030、048、050、055、063、065、068、069、070話の13枚を改善した。計35枚（重複3枚を除く）を `02df185` 以降で変更した。
- 最終ラウンド13枚は、修正前後の600px幅・320px幅比較シートで、文字の判読性と人物の顔・髪の視認性を確認した。下部に空きのある055、063、065話は文字を下部へ移し、068話は既存バナー内で文字を調整した。タイトルは320px表示でも読める大きさを保った。
- 変更は保持していた未加工PNGを土台にした文字配置・改行・文字サイズの調整のみ。人物や背景を描き直していない。すべてWebP、1672×941px、既存ファイル名のまま。記事側の画像URLも維持した。第001話画像とアイコン2枚は保全した。
- 70枚のコンタクトシート、最終ラウンド13枚の600px/320px修正前後比較3枚を更新・作成した。従来25枚の比較5枚も維持した。

## 検証結果

- `python scripts/validate_revision3.py` — PASS。70記事、振り返り、模試、メタデータ、設問、得点台帳、HTML構造、アイキャッチの配置と対応を確認。
- `python scripts/validate_coverage.py` — PASS。70記事の連続性と2024/2027版の62主要目標マッピングを確認。記事本文の全項目網羅を示す検査ではない。
- `python scripts/validate_datasets.py` — PASS。フィクスチャの件数、参照、時系列、リスク計算などを確認。
- `git diff --check` — PASS。
- 最終ラウンドで変更した13画像のGitHub raw URL — すべてHTTP 200。
- 画像ファイル — `cissp-001.webp`〜`cissp-070.webp` の70枚が連番で存在し、すべてWebP、1672×941px。
- `14301ae` からの画像差分 — 今回の13ファイルのみ。
- 保護対象SHA-256は変更前と一致。
  - `cissp/images/cissp-001.webp`: `1d0ba1c30ff21d6f174453a76d524789a7cba562a0f5a4365031f3872a843ad9`
  - `cissp/icon/icon-maki.webp`: `e9c010e42b25d4c158939443fe8f30e7ec65d4668e53d5ef337afc7c7a88b438`
  - `cissp/icon/icon-navi.webp`: `07a4594202511f3419118875774ef60571fba6f52a5fdc93752eb6ef6f0c618b`

## GitHub反映

- `kotadymo/blog-img` main: `6ee5205`、`14301ae`、`a9f0f2d`、`936c70e` — 既存25枚と今回13枚の文字レイアウト改善。最終確認で5枚の主タイトルを拡大した。
- `kotadymo/cissp-zine` main: 今回の更新で進捗CSV、コンタクトシート、比較画像、品質改善レポートを反映。
- 記事HTMLと画像URLは変更していない。既存URLのまま画像を差し替えた。
- 詳細な修正記録は [`eyecatch-quality-improvement.md`](eyecatch-quality-improvement.md)、一覧は [`eyecatch-contact-sheet.webp`](eyecatch-contact-sheet.webp)、進捗は [`../eyecatch-progress.csv`](../eyecatch-progress.csv) を参照。
