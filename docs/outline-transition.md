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
- 1.2では2024版が “5 Pillars of Information Security” という名称を挙げるが、2027版はCIA、真正性、否認防止、プライバシーの概念を維持し、その名称を外している。
- 1.5の調査類型は版ごとに記録する。2024版にはindustry standards investigationsがあるが、2027版では削除された。社内調査は記事の実務例であり、両版の公式類型として扱わない。
- 1.12は意識向上・教育・訓練プログラムの確立・維持に加えて測定（measure）を明記する。
- 2.5は資産の保持（retention）から資産管理（asset management）へ表現が拡張され、EOL/EOSが明示された。
- 5.1は物理・論理アクセスの「管理」と、プロビジョニング・制御・レビュー・取消しを明示する。
- 5.6は認証システムに加え、認可システムも実装する表現となった。
- 6.4はテスト出力だけでなく監査出力の分析を明記する。
- 7.4は基礎的な運用概念の例としてDefense in Depthを明示する。7.8は脆弱性ベース管理、7.13はBC計画演習を明記する。
- 3.6は2024版のquantum/QKD例から、2027版のpost-quantum/key distributionの記述へ変わった。3.7ではMITMがAdversary-in-the-Middleに改称され、AI脅威の例が追加された。
- 4.3ではremote workingが明記され、5.5では権限昇格の例に管理者グループ、最小権限、監査の観点が加わった。
- 6.2のred/blue/purple team演習は2024版の例であり、2027版の例示として転記しない。
- 7.10はwarm site、不変/暗号化バックアップ、7.11は優先順位と復旧指標、7.12は通信の例が具体化された。7.15のinsider threat、SNS、MFA fatigueは2024版の例であり、2027版の公式例と分ける。
- 8.2は2027版でSAST/DASTを例示する。SCAは8.4、SBOMは8.1に置かれる。IASTは2024版の8.2例で、2027版の例として扱わない。
- Software-defined securityは2024版の8.5から2027版の4.1へ移動した。2027版の8.5例はソースコード脆弱性、API保護、安全なコーディング標準。
- SASEは2027版の3.1に例示される。2024版には公式例として記載されず、記事037では2024版の試験例と混同しない実務補足として扱う。

## 2027版の下位項目・技術例の確認

2026-12-18に2024年版と2027年版の公式英語PDFを再取得し、本文テキストを抽出して全8ドメイン・62サブドメインを突き合わせた。2027版に追加・明確化された記述だけでなく、本文に残る具体的な例示も照合対象とした。次表は2027版の範囲を記事で確認するための要約であり、公式PDFの全文章の逐語転記ではない。下位項目の実際の原稿説明、演習問題、レビュー状態は `docs/review/revision-2-syllabus-audit.csv` に記録する。

| ドメイン・項目 | 2027版で確認する下位項目・例示 | 主な記事 |
|---|---|---|
| D1 1.1〜1.3、1.6、1.10 | 1.1のAI倫理、1.2のCIA・真正性・否認防止（2024版の “5 Pillars” 呼称は2027版で削除）、ガバナンスの維持、組織再編・委員会、役割、ISO/NIST/COBIT/SABSA/PCI DSS/FedRAMP、due care/diligence、方針/標準/手順/指針、脅威モデリング | 001〜006、009、013 |
| D1 1.4、1.5 | サイバー犯罪、知的財産、輸出入、越境移転、複数法域のプライバシー法（GDPR、CCPA、PIPL、POPIA、HIPAA）、調査種別（2024版のindustry standardsは2027版で削除。社内調査は編集上の例） | 007、008 |
| D1 1.7〜1.9 | BIAと外部依存、採用・異動・退職・委託者契約/SLA、リスク評価と範囲、保険・緩和、統制種別、評価・継続監視・報告・成熟度 | 010〜012、015 |
| D1 1.11、1.12 | 供給製品の改ざん・偽造・埋込み・評判リスク、第三者評価、最低要求、SLA、silicon root of trust、PUF、SBOM。意識向上方法、内容更新、効果測定、関係者参加 | 014、015、065 |
| D2 2.1〜2.3 | 情報・資産分類、物理・電子取扱い、転送中/保管中の暗号化、媒体破壊、所有者、実体/無形資産の棚卸しと管理 | 016〜018、020 |
| D2 2.4〜2.6 | データ管理方針、役割、収集/所在/保守/保持/残留/破壊、資産のEOL/EOS・保持・廃止、データ状態、スコープとテーラリング、DRM/DLP/CASB/CNAPP | 019〜021 |
| D3 3.1〜3.4 | 脅威モデリング、最小権限、多層防御、安全な既定値、fail securely、SoD、単純化、Zero Trust、privacy-enhancing technologies、shared responsibility、SASE、well-architected、職務ローテーション、two-person integrity。SASEは2027版の公式詳細例として037で相互参照。セキュリティモデル、メモリ保護、TPM、HSM、暗号 | 022〜024、037 |
| D3 3.5〜3.7 | クライアント/サーバ/DB/暗号/OT・ICS/クラウド/分散/IoT/マイクロサービス/コンテナ/組込み/HPC/エッジ/仮想化/供給網/自律/量子システム。共通鍵・公開鍵・楕円曲線・耐量子、PKI、鍵ライフサイクル、署名/証明書。暗号解読、実装・タイミング・サイドチャネル・Adversary-in-the-Middle・ゼロデイ・AI脅威等の概念。3.6のpost-quantum/key distribution、3.7の改称と例示を版別に扱う | 025〜029 |
| D3 3.8〜3.10 | 施設設計と配線室・サーバ室・媒体/証拠保管・作業区域・HVAC・火災・環境・電源。要求から設計/実装/統合/V&V/継続レビュー/移行/運用/安全な廃止までのライフサイクル | 030、031、062 |
| D4 4.1〜4.3 | OSI/TCP-IP、IPv4/IPv6（unicast/broadcast/multicast/anycast）、保護プロトコル、収束型通信（iSCSI/VoIP/InfiniBand over Ethernet/Compute Express Link）、transport topology・planes・cut-through/store-and-forward、性能・トラフィック方向、物理/論理/マイクロ分割、無線/モバイル/CDN/SDN/SD-WAN/VPC/監視/software-defined security。software-defined securityは2024版8.5から移動した2027版4.1の例。SASEは3.1に配置。インフラ・伝送媒体の物理保護・NAC・端末保護。共同作業、remote workingを含む遠隔アクセス、第三者回線、データ通信 | 032〜039 |
| D5 5.1〜5.3 | 情報/システム/機器/施設/アプリ/サービス/IDへの物理・論理アクセスを付与・管理・見直し・取消し。ID登録と本人確認、AAA、セッション、資格情報保管、SSO、JIT、FIDO/WebAuthn/passkeys/生体、オンプレミス・ハイブリッド・クラウド連携 | 040〜043、047 |
| D5 5.4〜5.6 | RBAC/RuBAC/MAC/RAdAC/ABAC、PDP/PEP、プロビジョニング・失効、ロール遷移、管理者グループ/sudoを含む権限昇格と利用監査、サービスアカウント、認証と認可の両システム | 044〜047 |
| D6 6.1〜6.3 | 内部/外部/第三者・場所別の評価。脆弱性・侵入・ログ・合成・コード・誤用ケース・インターフェース・攻撃シミュレーション・適合性・カバレッジ。red/blue/purple team演習は2024版の例に限る。アカウント、承認、指標、バックアップ、訓練、DR/BCのプロセスデータ | 048〜050、052〜053 |
| D6 6.4〜6.5 | テストと監査の出力、是正、例外処理、責任ある開示。組織内外・第三者・場所を踏まえた監査 | 051〜053 |
| D7 7.1〜7.6 | 調査・証拠・フォレンジックと対象アーティファクト、ログ/IDPS/SIEM/SOAR/UEBA/脅威情報/外向き監視・DLP・継続的チューニング。構成管理、最小権限/SoD/PAM/職務ローテーション、媒体/データ状態、検知から報告・復旧・教訓までのインシデント対応 | 008、054〜057 |
| D7 7.7〜7.9 | ファイアウォール、IDS/IPS、許可/拒否リスト、第三者DDoS対策/MSP、サンドボックス、ハニーポット、EDR/XDR、AI/ML検知。脆弱性ベースのパッチ管理と変更管理 | 055、058 |
| D7 7.10〜7.13 | クラウド/オンサイト/オフサイト/不変/暗号化バックアップ、コールド/ウォーム/ホットサイト、複数処理拠点、HA/QoS/耐障害性。DRの要員・連絡・評価・復元・訓練・教訓・指標（MTTR/MTBF）。読合せ、机上、walkthrough、simulation、parallel/full interruption、連絡、BC計画演習 | 059、060 |
| D7 7.14〜7.15 | 外部/内部物理統制、移動、緊急管理、セキュリティ訓練、強要への対応。insider threat、SNS、MFA fatigueは2024版の例または記事の編集上の適用として区別 | 030、061 |
| D8 8.1〜8.3 | Agile/Waterfall/DevOps/DevSecOps/SAFe、CMM/SAMM、運用・変更、統合製品チーム、SSDF、SBOM、shift left。メモリ安全な言語、ライブラリ、ツール、IDE、runtime、CI/CD、構成管理、リポジトリ、SAST/DAST。変更監査・ログとリスク分析による有効性評価 | 062〜064、067 |
| D8 8.4〜8.5 | COTS/OSS・SCA/第三者/管理・クラウドサービス（SaaS/IaaS/PaaS/FaaS）。ソースコード脆弱性、API保護、安全なコーディング標準。2027版のSCAは8.4、IASTは同版の8.2例ではない | 065〜067 |

この確認で、2027版が追加・拡張した特に重要な具体例はAI倫理（1.1）/脅威、データ暗号化、CNAPP、HSM、供給網/自律/量子システム、耐量子暗号、継続的セキュリティレビュー、software-defined security（4.1）、JITとパスワードレス認証、RAdAC、監査出力/責任ある開示、EDR/XDR、不変バックアップ/復旧メトリクス、SSDF/SBOM/shift left、FaaSである。AI倫理は1.12の公式例ではなく1.1に関連づける。adaptive authenticationやAIモデルの具体的リスクなど、公式PDFに明記されない実務例は「編集上の応用」として公式例から区別する。例示は学習対象を具体化するが、各例を独立した試験タスクとみなさない。

## 記事・設問への適用

- `docs/syllabus-mapping.csv` に公式2024版と公式2027版の項目対応を分けて記録し、下位項目のレビュー状況は `docs/review/revision-2-syllabus-audit.csv` と相互参照する。
- `2027-supplement` の行は別個の公式サブドメインではない。公式PDFに明記された例を扱うものと、公式項目への編集上の応用を分け、各行に関連する番号を付す。詳細は `docs/syllabus-mapping.csv` の状態欄と出典欄を参照する。
- 2026-12-17時点では2024版が現行、2027版は発表済みの次期版である。教材ではこの基準日と、受験日による適用版の違いを示す。
- 069の問題配分は、固定式100問の独自練習用として上表を使用する。CAT、公式の出題形式、尺度得点、実試験の難度を再現すると説明しない。
- 公式Outlineの適用日後に教材を公開・更新する場合、ISC2のページと公式PDFの最新版を再確認する。

記事範囲の対応表はサブドメインと記事の範囲を示す索引であり、記事本文の下位項目を確認した証拠ではない。独立レビューで版別の例示に関する分類修正が見つかったため、項目ごとの本文証拠とレビュー状態は `docs/review/revision-2-syllabus-audit.csv` に残す。全行の内容監査が完了するまで、対応表だけを根拠に本文網羅を主張しない。

## 出典と確認記録

公式資料の確認日：2026-12-17。2024年版PDF、2027年版PDF、およびISC2の改訂案内を取得。PDFで適用日、ドメイン名、比率、全62サブドメイン番号と見出しを確認した。最終記事レビュー記録日：2026-12-18。2027年版PDFの取得前に記載されていた「新版全文未取得」「比率は二次資料」という記述は、一次資料確認により更新した。
