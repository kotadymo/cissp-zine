# CISSPシリーズ アイキャッチ品質改善

## 実施内容

第001〜070話のアイキャッチを、タイトルや副題が人物の顔・髪に重ならないか、600px表示と320px表示で確認した。従来25枚の修正に続き、最終調整として13枚の文字配置と改行を見直した。

今回改善した13枚:

- 優先度高: 017、055、063、065、069
- 優先度中: 011、018、020、030、048、050、068、070

従来25枚と今回13枚のうち、068・069・070話が重複するため、`02df185` 以降に変更した画像は計35枚。

先行して改善した25枚: 015、024、027、031、032、033、035、038、041、042、045、046、047、051、052、053、054、056、057、064、066、067、068、069、070。

## 変更方法

すべて保持していた未加工PNGを土台に再配置した。人物や背景を描き直していない。タイトル、副題、記事番号を顔や髪に重ねず、文字を過度に縮小しないように位置と改行を調整した。下部に十分な空きがある055・063・065話は、その余白へ文字を移した。068話は既存バナー内で文字を調整し、017話は人物にかからない右上の空間へ移した。ファイル名、WebP形式、1672×941pxの寸法、記事側の画像URLは維持した。

## 確認結果

- 最終ラウンド13枚すべてについて、修正前後を600px幅と320px幅で比較した。
- タイトルが顔や髪に重ならず、人物の視認性が保たれていることを確認した。
- 320px幅でも主タイトルを読みやすい大きさに保ち、タイトル・副題・記事番号が相互に干渉しない配置を確認した。最終確認で011、017、018、020、030話の主タイトルを拡大した。
- 第001話の画像と `icon-maki.webp`、`icon-navi.webp` は変更していない。

## 比較・一覧

- [70枚のコンタクトシート](eyecatch-contact-sheet.webp)
- 今回の修正前後比較: [最終ラウンド1枚目](eyecatch-quality-final-round-01.webp)、[2枚目](eyecatch-quality-final-round-02.webp)、[3枚目](eyecatch-quality-final-round-03.webp)。各比較シートに600px幅と320px幅の表示を掲載。
- 従来25枚の修正前後比較: [1枚目](eyecatch-quality-before-after-01.webp)、[2枚目](eyecatch-quality-before-after-02.webp)、[3枚目](eyecatch-quality-before-after-03.webp)、[4枚目](eyecatch-quality-before-after-04.webp)、[5枚目](eyecatch-quality-before-after-05.webp)。
- 話数ごとの状態: [進捗CSV](../eyecatch-progress.csv)

## GitHubと検証

- `kotadymo/blog-img` main に今回の13枚を反映。最終画像コミットは `936c70e`。
- `kotadymo/cissp-zine` main に進捗CSV、コンタクトシート、比較シート、監査記録を反映。
- 変更した13個のGitHub raw URLはHTTP 200。画像URLは維持しているため記事HTMLの変更はない。
- `python scripts/validate_revision3.py`、`python scripts/validate_coverage.py`、`python scripts/validate_datasets.py`、`git diff --check` で検証。
- 詳細な最終監査は [`eyecatch-final-audit.md`](eyecatch-final-audit.md)。
