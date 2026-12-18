# 2024→2027 試験範囲移行記録

最終確認日：2026-12-17。ISC2の公式CISSP Exam Outlineページと、そこからリンクされた英語版PDFの両方を確認した。2027版PDFは入手済みであり、未確認ではない。適用日は2027-04-15。記事と問題には対象版を明示する。

## 公式一次資料

- ISC2 CISSP Exam Outline landing page: https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline
- ISC2 2027 Exam Outline announcement: https://www.isc2.org/insights/2026/11/cissp-exam-outline-update
- ISC2 2027 English Exam Outline PDF (effective 2027-04-15): https://edge.sitecorecloud.io/internationf173-xmc4e73-prodbc0f-9660/media/Project/ISC2/Main/Media/documents/exam-outlines/2027/EXAMS-CISSP-Exam-Outline-English-RB-Revised-1016-ENU-2.pdf
- ISC2 2024 English Exam Outline PDF (effective 2024-04-15): https://edge.sitecorecloud.io/internationf173-xmc4e73-prodbc0f-9660/media/Project/ISC2/Main/Media/documents/exam-outlines/CISSP-Exam-Outline-April-2024-English.pdf

両PDFの全ページを取得して本文を抽出し、8領域の名称・比率、62件の最上位サブドメイン番号と見出しを照合した。2027版は2024版と同じ8領域・62番号を保持する。番号が同じでも項目文言や例示がすべて同じという意味ではないため、`docs/syllabus-mapping.csv` に版別の対応を持たせる。

## ドメイン名と出題比率

| 領域 | 2024版名称 | 2024比率 | 2027版名称 | 2027比率 | 2027の100問練習用配分 |
|---|---|---:|---|---:|---:|
| D1 | Security and Risk Management | 16% | Security Governance and Risk Management | 13.6% | 14 |
| D2 | Asset Security | 10% | Asset Security | 12% | 12 |
| D3 | Security Architecture and Engineering | 13% | Security Architecture and Engineering | 12.8% | 13 |
| D4 | Communication and Network Security | 13% | Communication and Network Security | 12.8% | 13 |
| D5 | Identity and Access Management (IAM) | 13% | Identity and Access Management (IAM) | 13.6% | 13 |
| D6 | Security Assessment and Testing | 12% | Security Assessment and Testing | 11.2% | 11 |
| D7 | Security Operations | 13% | Security Operations | 12.8% | 13 |
| D8 | Software Development Security | 10% | Software Development Security | 11.2% | 11 |
| 合計 |  | 100% |  | 100% | 100 |

整数配分は2027比率に対する最大剰余法で作成した。小数の剰余が同率となる領域は領域番号の昇順で扱う。この100問は教材内の固定式模擬試験の配分案であり、公式試験の問題数や形式を表すものではない。

## 確認した主な文言変更

- D1の名称に「Governance」が加わった。1.3はセキュリティガバナンスの評価・適用に加え、維持（sustain）を明記する。
- 1.12は意識向上・教育・訓練プログラムの確立・維持に加えて測定（measure）を明記する。
- 2.5は資産の保持（retention）から資産管理（asset management）へ表現が拡張され、EOL/EOSが明示された。
- 5.1は物理・論理アクセスの「管理」と、プロビジョニング・制御・レビュー・取消しを明示する。
- 5.6は認証システムに加え、認可システムも実装する表現となった。
- 6.4はテスト出力だけでなく監査出力の分析を明記する。
- 7.4は基礎的な運用概念の例としてDefense in Depthを明示する。7.8は脆弱性ベース管理、7.13はBC計画演習を明記する。

その他の変更・例示は公式PDFの該当する全サブドメイン本文と照合し、記事の文脈に応じてシラバス表と本文へ反映する。上記は代表例の要約であり、完全な差分一覧ではない。

## 記事・設問への適用

- `docs/syllabus-mapping.csv` に公式2024版と公式2027版の項目対応を分けて記録する。
- `2027-supplement` の行は別個の公式サブドメインではない。公式PDFに明記された例を扱うものと、公式項目への編集上の応用を分け、各行に関連する番号を付す。詳細は `docs/syllabus-mapping.csv` の状態欄と出典欄を参照する。
- 2026-12-17時点では2024版が現行、2027版は発表済みの次期版である。教材ではこの基準日と、受験日による適用版の違いを示す。
- 069の問題配分は、固定式100問の独自練習用として上表を使用する。CAT、公式の出題形式、尺度得点、実試験の難度を再現すると説明しない。
- 公式Outlineの適用日後に教材を公開・更新する場合、ISC2のページと公式PDFの最新版を再確認する。

2026-12-18の最終校閲では、全70話の独立レビューを行い、`2024`・`2027` の主項目対応246行を記事範囲レベルで確認済みにした。これは2027版の全箇条書きを全記事へ逐語対応させた差分監査を意味しない。公式例の扱いと編集上の応用は、25件の補足行で区別する。公開前には2027年版の詳細記述と各記事をもう一度照合する。

## 出典と確認記録

公式資料の確認日：2026-12-17。2024年版PDF、2027年版PDF、およびISC2の改訂案内を取得。PDFで適用日、ドメイン名、比率、全62サブドメイン番号と見出しを確認した。最終記事レビュー記録日：2026-12-18。2027年版PDFの取得前に記載されていた「新版全文未取得」「比率は二次資料」という記述は、一次資料確認により更新した。
