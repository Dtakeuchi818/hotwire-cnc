# Development Status

最終更新: 2026-12-21（文書改訂 0.2.0-draft）
状態: Phase 1・7（Task 7.2 DONE） / IN_PROGRESS（Task 1.1 DONE、Task 0.4はWindows確認待ち、Task 0.1はライセンス保留）

## 現在の地点

- 完成形・機能構成・リポジトリ命名規則を設計方針として整理済み。
- 本文書一式を作成済み。親リポジトリのリモート設定と初回コミットをローカルで確認済み。購入済み部品3点と上下駆動ユニット片側の製作状況を記録済み。機械側のCADは前提にせず、仕様は必要時にユーザーへ確認する。実機試験は未実施。このPCの開発環境はUbuntu 24.04。Git、エディタ、uv、Python 3.12を確認済み。Windows 11での確認は別途行う。
- 親リポジトリ名は `hotwire-cnc`、子は `hotwire-cnc_〇〇`。
- 通常の作業ブランチは親・FWともに `main`。今回の記録更新前、親のHEADは `de768e8`、FWのHEADは `871ad9b`。いずれも手元の `origin/main` と一致。
- 親・FWの `origin` は `repositories.yaml` に記録。GitHub上の公開範囲と最新状態は今回ネットワーク経由で確認していない。
- ライセンス設定は今回保留。公開・配布前に再検討する。
- Windows 11 x64とUbuntu 24.04 LTS x64の両方をネイティブ開発の対象とする。V1.0はブラウザGUIを標準とし、Windowsでは開発ツール未導入のPCでインストーラから導入し、ショートカットで起動できることを受入条件とする。
- Task 0.2・0.3と0.5〜0.7を完了。Task 0.4はUbuntuの確認を完了し、Windowsの確認待ち。Task 1.1ではESP-IDF v6.1.1で初期FWをビルドした。

## 次に着手するタスク

翼設計は次にTask 7.3（補間・共通対応点）へ進む。以下は並行するFW側の予定。

| 項目 | 内容 |
|---|---|
| Task | 1.2 |
| 対象 | hotwire-cnc_firmware |
| 目的 | ESP32-S3単体でファームウェアのビルド・USB書き込み・シリアル出力を確認する |
| 依存・保留 | このPCのUbuntu環境は確認済み。Task 0.4のWindows確認とTask 0.1のライセンス選定は別途対応 |
| 作業 | Ubuntuで基板単体をUSB接続してポートを確認し、ユーザー許可のもとで書き込み・出力確認を行う。Windowsでも別途再現する |
| 完了条件 | 両OSでビルド・書き込みを再現し、起動ログを記録する |

## 実装・試験の状況

| 系統 | 状態 | 記録 |
|---|---|---|
| 機械・CAD | 一部確認 | 上下駆動ユニット片側は設計済み・製作中（ユーザー申告）。CADファイルは不要。他ユニットの仕様は必要時に確認 |
| 回路・部品 | 一部確認 | 購入済みのESP32-S3開発ボード、TMC2209モジュール、上下駆動用モータを下記に記録 |
| FW・PCソフト | 一部確認 | UbuntuのESP-IDF v6.1.1で初期FWをビルド済み。PCソフトは未着手 |
| 実機試験 | 未確認 | 本文書作成時に試験していない |
| 配布 | 未着手の想定 | 実リポジトリ・成果物の有無を確認する |

## 購入済み部品（Task 0.7）

| 部品 | 購入情報（ユーザー申告） | 仕様との差・確認事項 |
|---|---|---|
| MCU開発ボード | Freenove ESP32-S3 開発ボードキット、8 MBフラッシュ | 仕様書の開発ボード候補はDevKitC系。購入品の基板型番・リビジョン、ピン配置、USB方式はPhase 1で確認 |
| ステッパーモータードライバー | TMC2209 V2.0モジュール、商品表記2.5 A、TMC2208対応表記あり | ドライバーの系列は設計候補と一致。メーカー・基板リビジョン・購入数量・電気定格は未確認。商品表記から連続許容電流や実機の電流設定を決めず、Phase 2でモジュールとモータの定格を確認 |
| 上下駆動用モータ | NEMA 17、42 × 23 mm、1.8°、2相4ピン、ケーブル1 m。商品表記DC 12 V。ブラケット・カップリング付き | 仕様書の薄型NEMA 17（23 mm級）候補と外形が一致。メーカー型番、相電流、保持トルク、コイルのピン配列は未確認。商品表記の12 Vはモータ電源電圧やTMC2209の電流設定として採用していない |

電源は当面ACアダプタを使用する。接続先に合う出力電圧・電流・極性は使用前に確認し、追加電源は必要になった時点で検討する。動作範囲などの機械定数は必要時にユーザーへ確認して設定する。

## 保留事項

- GitHub上の公開範囲、ライセンス。
- Task 0.1はライセンス設定を保留しているため、ROADMAP上は未完了。
- Freenove基板の型番・USB方式、WindowsでのESP-IDF v6.1.1導入・ビルド確認、uv/Pythonパッチ/Node.jsの固定版。
- モータ・ドライバ・電源の正確な定格、スイッチ入力回路、GPIO配置、保護・遮断方式。
- 機械幅・各軸ストローク、電熱線有効長・ばね余裕、非通電落下防止方式。
- 加工速度、停止距離、位置/加工精度、張力、加熱電力等の安全上限・合格基準。
- 通信・データスキーマの具体的な実装形式（docs/INTERFACES.mdは初期案）。

## セッション記録（追記する）

### 2026-11-28 — 計画文書作成

- 対象: 親リポジトリ向け文書一式。
- 変更: システム仕様、ロードマップ、AGENTS、開発環境、インターフェース、安全、テンプレート、管理用YAML。
- 確認: 文書の内部整合性のみ。ソフトのビルド・実機・GitHubへの反映は未実施。
- Git: 未確認。
- 次: Phase 0.1から実環境を確認する。

以降、セッション終了時には日時、タスク、対象リポジトリ、ブランチ/SHA、変更、テストと結果、未確認事項、次の作業を追記する。現在の地点も同時に更新する。

### 2026-11-28 — 文書改訂 0.2.0-draft

- GUI表示環境の分離、OS別クリック起動、将来の専用ウィンドウ評価を追加。初回操作ガイドと改行管理を追加。
- 確認済み: 文書の整合性・アーカイブ検査のみ。ローカルPCの環境、GitHub状態、実装・ハード試験は未確認。
- 次のタスクは0.1のまま。既に初期化・push済みの場合は実状態を確認してから進捗更新する。

### 2026-12-05 — Task 0.1 Git状態確認・記録

- 対象: `hotwire-cnc`、ブランチ `main`。
- 確認: `git status --short --branch`、`git branch -vv`、Git設定を確認。`main` は `origin/main` を追跡し、確認時点のHEADとローカルのリモート追跡参照は `abe704bd9a0532427e09e8ea203ce547ed0ab666` で一致していた。
- リモート: `origin` は `git@github.com:Dtakeuchi818/hotwire-cnc.git`。ネットワーク経由でGitHub上の最新状態や公開範囲は再確認していない。
- 変更: `repositories.yaml` に親リポジトリURLと確認状態を記録。親自身の `revision` は自己参照を避けるため `null` のままとした。
- 保留: ライセンス設定。Task 0.1とROADMAPのチェックは未完了のまま。
- Git: 記録時点では未コミット。後に更新を `a05be1c` に収録。
- 次: Task 0.2で必須文書の存在、相互リンク、現在の実態との整合を確認する。

### 2026-12-05 — Task 0.2 必須文書レビュー

- 対象: `hotwire-cnc`、ブランチ `feature/0.2-doc-review`、開始時のHEAD `a05be1c`。
- 確認: 必須文書5点の存在、Markdownの相対リンク、Phase 15の位置付け、暫定仕様の表記、Gitと進捗記録の整合を確認。
- 変更: READMEのロードマップ案内と改訂履歴リンク、ROADMAPのチェック説明とTask 0.2、進捗文書のGit記録と次タスクを更新。
- 検証: `git status --short --branch`、`git log -1 --oneline` でGit状態を確認。Pythonで追跡対象Markdownの相対リンクを検査し、`git diff --check` を実行。
- 未確認: GitHub上の公開範囲と最新状態、開発環境、実機試験。ライセンスは保留。
- Git: 文書変更は未コミット。
- 次: Task 0.3で設計仕様をレビューする。

### 2026-12-05 — Task 0.3 設計仕様レビュー

- 対象: `hotwire-cnc`。開始時のHEADは `a05be1c`。Task 0.2の変更が未コミットのため、同じ `feature/0.2-doc-review` 上に追記した。
- 確認: SYSTEM_SPEC、INTERFACES、SAFETY、DEVELOPMENT_GUIDEをROADMAPと照合。座標・単位、DAT/CAD輪郭と対応点、通信・停止、Windows/Ubuntu開発とOS別配布の方針を確認。
- 変更: INTERFACESの一時停止時の加熱OFFをSAFETYに合わせ、G-codeの送り速度の単位換算を明記。SYSTEM_SPECの軸表記と誤記、開発ガイドの親revisionの説明を修正。
- 未確定: 基板型番・USB方式はPhase 1、部品定格・機械寸法は棚卸しと個別試験、通信形式・状態遷移・タイムアウトはPhase 3以降、輪郭スキーマと検証閾値はPhase 7–9で扱う。停止距離・性能・加工の合格値は試験に先立って設定し、実測で評価する。
- 検証: Markdownの相対リンクをPythonで確認し、`git diff --check` を実行。ビルド・実機試験は未実施。
- Git: 文書変更は未コミット。
- 次: Task 0.4で開発環境をOSごとに確認する。

### 2026-12-05 — Task 0.4 開発環境の確認

- 対象: `hotwire-cnc`。Task 0.2・0.3の未コミット変更がある `feature/0.2-doc-review`（HEAD `a05be1c`）に追記。
- Ubuntu 24.04.5 LTS x86_64: `git --version` で2.43.0、`code --version` でVS Code 1.142.0（x64）、`nano --version` で7.2を確認。システムの `python3.12` でコードを実行し、3.12.3を確認。
- Ubuntuのuv: PATH、利用可能なキャッシュ、APTの候補を確認したが見つからなかった。この環境から公式配布元、PyPI、GitHubに接続を試みたが名前解決に失敗し、uvの導入と `uv python find 3.12` は未実施。
- Windows 11 x64: 実行環境がないため未確認。
- 検証: 上記の実行結果を記録し、`git diff --check` を実行。採用版は両OSでの確認後に `toolchain.yaml` に記録する。
- Git: 文書変更は未コミット。
- 次: 配布元に接続できるUbuntu環境でuvとPython 3.12の確認を完了し、Windowsでも同等の確認を行う。Task 0.4はIN_PROGRESS。

### 2026-12-05 — Task 0.4 Ubuntu側の確認完了

- このPCではUbuntu 24.04を開発環境として使用する。
- ユーザー導入後の `uv --version` は0.13.13。既定キャッシュには実行環境から書き込めなかったため、`UV_CACHE_DIR` を `/tmp` 配下に設定し、`uv python find 3.12` が `/usr/bin/python3.12` を返すことを確認。Pythonは3.12.3。Git 2.43.0、VS Code 1.142.0も再確認した。
- Windows 11の確認は未実施。Task 0.4はIN_PROGRESSとし、両OS確認後に採用版を固定する。
- Git: `feature/0.2-doc-review` 上の文書変更は未コミット。`git diff --check` を実行。
- 次: UbuntuでTask 0.5のリポジトリ管理を進める。

### 2026-12-05 — 開発OSとWindows配布の要件確認

- このPCはUbuntuを継続使用する。READMEと開発ガイドに両OSでの開発方針を明記し、ROADMAP 14.6にWindowsのインストール・起動・アンインストールの確認条件を記載した。
- 検証: `git diff --check`。Windowsの開発環境確認と配布物のビルド・動作確認は未実施。
- Git: 文書変更は `feature/0.2-doc-review` 上で未コミット。
- 次: Task 0.5。Windows開発環境の確認はTask 0.4に残す。

### 2026-12-05 — uv仮想環境の確認と配布方針

- Ubuntuの親リポジトリで `uv venv --python /usr/bin/python3.12 .venv` を実行し、仮想環境内のPython 3.12.3を起動した。`git check-ignore .venv` で除外を確認。Python本体はシステム版を使用。
- 初回手順と開発ガイドに、両OSでの仮想環境の作成・再現手順と、Windows版に同梱するPythonランタイムの扱いを記載した。
- 検証: `git diff --check`。Windows環境の確認と配布ビルドは未実施。
- Git: `feature/0.2-doc-review` 上で未コミット。次はTask 0.5。

### 2026-12-05 — Task 0.5 リポジトリ管理

- `scripts/repositories.py` に状態確認と新規取得を実装。既存パスは取得対象から除外し、指定されたSHAは準備用ディレクトリで確認後に配置する。管理YAMLと開発ガイドを同期した。
- UbuntuのPython 3.12とシステムのPyYAML 6.0.1で、実ワークスペースの状態確認と、一時ローカルリポジトリでの取得、SHA固定、変更の検出と再取得時の保護、誤ったSHAの拒否と再試行を検証。 `git diff --check` を実行。
- `uv run --script` の初回依存解決は、実行環境からPyPIを名前解決できず未確認。Windows動作と実リモートからの取得も未確認。
- Git: `feature/0.2-doc-review` 上に未コミット。次はTask 0.6。

### 2026-12-05 — Task 0.6 Git運用・CI・実験記録

- 開発ガイドにブランチからレビュー・統合までの流れ、Windows/UbuntuのPCパッケージ検査、固定ESP-IDFでのFWビルド方針を記載した。実験ログに試験ゲートへのリンクと実施状態欄を追加した。
- 検証: Markdownのローカルリンクと該当見出しを確認し、`git diff --check` を実行。CIワークフローの実装・実行は対象リポジトリの作成段階で行う。実機試験は未実施。
- Git: 既存変更と同じ `feature/0.2-doc-review`（HEAD `a05be1c`）で未コミット。
- 次: Task 0.7で既存CAD、購入部品、実機の製作状況を棚卸しする。

### 2026-12-05 — Task 0.7 購入部品の棚卸し開始

- ユーザー申告の購入済み部品2点を記録し、設計候補との差と未確認事項を整理した。機械定数は機械構成と実測に合わせて後から設定する方針を仕様書に明記した。
- リポジトリ内の主要なCAD・回路図・部品表のファイル名を検索し、該当ファイルは見つからなかった。リポジトリ外のCADと実機製作状況は未確認。実機試験は未実施。
- 検証: `git diff --check`。Git: `feature/0.2-doc-review` 上で未コミット。
- 次: CAD・製作状況と残りの部品情報を確認する。Task 0.7はIN_PROGRESS。

### 2026-12-05 — Task 0.7 上下駆動ユニット・モータの追記

- ユーザー申告に基づき、上下駆動ユニット片側が設計済み・製作中であることと、薄型NEMA 17モータの商品表記を記録した。
- CADファイル、残りの駆動ユニット、電源は未確認。モータの型番・相電流・結線の確認はPhase 2で行う。実機試験は未実施のため、Task 0.7はIN_PROGRESS。
- 検証: `git diff --check`。Git: `feature/0.2-doc-review` 上で未コミット。

### 2026-12-05 — Task 0.7 初回棚卸し完了・ESP-IDF採用版

- ユーザー確認により、当面の電源はACアダプタとし、追加電源は必要時に検討する。機械側のCADは前提から外し、機械仕様は必要になった時点で確認する。購入部品と製作状況の初回棚卸しを完了した。
- ESP32-S3向けにESP-IDF v6.1.1を採用し、`toolchain.yaml` に記録した。[Espressif公式リリース](https://github.com/espressif/esp-idf/releases/tag/v6.1.1) を確認。導入・ビルド・実機試験は未実施。
- 検証: `git diff --check`。Git: `feature/0.2-doc-review` 上で未コミット。
- 次: Task 1.1でUbuntuのFW開発環境とひな形を整える。

### 2026-12-05 — Task 1.1 初期ファームウェアのビルド

- 親の隣に `hotwire-cnc_firmware` をローカルで初期化。ESP32-S3をCMakeで指定し、商品表記に合わせて8 MBフラッシュを `sdkconfig.defaults` に設定した。起動確認用のログを出す最小C++アプリを作成した。
- UbuntuでEIMの環境有効化スクリプトを読み込み、`idf.py --version` でv6.1.1を確認。`idf.py build` が成功し、`build/hotwire_cnc_firmware.bin` を生成した。
- 親の状態確認スクリプトで初回コミット前のFWリポジトリも表示できるようにした。`git diff --check` を実行。
- Windowsのビルド、基板への書き込み、シリアル出力は未確認。基板固有GPIO・USBコンソール方式は現物確認後に設定する。
- Git: FWは `feature/1.1-bootstrap` 上の初回コミット前。親は `feature/0.2-doc-review` 上で未コミット。
- 次: Task 1.2で基板単体へのUSB書き込みと起動ログを確認する。

### 2026-12-05 — 通常の作業ブランチをmainに変更

- ユーザー指定により、通常はローカルの `main` を使う。親の `main` は `feature/0.2-doc-review` の既存コミット `31aeb2e` までfast-forwardした。FWは初回コミット前のステージ済みファイルを保持して `main` に切り替えた。
- 検証: 両リポジトリの `git status --short --branch` と親の `git diff --check`。文書更新は未コミット。pushは未実施。
- 次: Task 1.2。

### 2026-12-05 — 作業終了時の記録

- 機械: 上下駆動ユニット片側は設計済み・製作中。ESP32-S3開発ボード、TMC2209、上下駆動用NEMA 17を棚卸しした。動作範囲などの機械仕様は必要になった時点で確認する。
- 開発環境: Ubuntu 24.04でuvとPython 3.12の仮想環境を確認済み。ESP-IDFはEIMが用意する専用環境を使い、v6.1.1に固定した。
- FW: Task 1.1を完了。Ubuntuで `idf.py build` が成功し、`build/hotwire_cnc_firmware.bin` を生成。今回の終了確認では成果物の存在を確認した。Windowsでのビルド、基板への書き込み、シリアル出力は未確認。
- Git: `git status --short --branch`、`git log`、FWの `git remote -v` と `git branch -avv` を確認。記録更新前は親の `main` が `de768e8`、FWの `main` が `871ad9b` で、どちらも作業ツリーはクリーン。FWのリモートURLを管理YAMLに追記した。親の今回の文書・管理YAMLの更新は未コミット。
- 次: Task 1.2。Ubuntuで駆動・加熱回路から切り離したESP32-S3開発ボードをUSB接続し、ポートを確認する。書き込みの許可と条件を確認した後、`Hello from HotWire CNC firmware` のシリアル出力を記録する。Windowsでの再現は別途行う。

### 2026-12-21 — Task 7.1 IN_PROGRESS

- 兄弟の hotwire-cnc_wing-designer をローカルmainで初期化。CLI、uv.lock、テスト、wheel導入例、README、両OS用GitHub Actionsと試験成果物の保存を整備。親のrepositories.yamlはlocal。親はde768e8に未コミット変更あり、子は初回コミット前。外部作成・pushなし。
- Ubuntu 24.04.5、Python 3.12.3、uv 0.13.13。uv sync --locked、uv run --locked wing-designer --help / --version、uv run --locked python -m unittest discover -s tests（3件）、uv build、uv run --locked python examples/check_wheel.py（新環境で3件）が成功。管理予定ファイルのみの別ディレクトリでも空キャッシュから同期・ビルド・wheel試験成功。
- PyPIのDNS解決失敗でuv add --dev pytestは未完。requirements-test.txtにテスト依存を固定し、ローカルは PYTHONPATH=/usr/lib/python3/dist-packages .venv/bin/python -m pytest -q で既存pytest 7.4.4を利用し3件成功。CIのpytest 8.3.5は未検証。
- 次はGitHub登録後の両OS CIと成果物確認。Windows 11実機確認は別途。ライセンス未決定。7.1の完了チェックは保留。後続は7.2。FW・実機操作なし。

### 2026-12-21 — Task 7.1 DONE

- ユーザーが子の初回コミットをpush。git status -sb、git branch -avv、git remote -vでmainとorigin/mainの一致（589712e）と作業ツリーに変更がないことを確認。
- git ls-remoteはDNSエラー。GitHub APIで[初回pushのCI](https://github.com/Dtakeuchi818/hotwire-cnc_wing-designer/actions/runs/50769698414)を確認。Ubuntu 24.04、Windows Server 2022とも成功し、各成果物を確認。Windows 11実機は未確認。
- 親のrepositories.yamlにURLを登録し、ROADMAPの7.1を完了に更新。親は未コミット。次は7.2（Selig/Lednicer形式のDAT入力）。

### 2026-12-21 — Task 7.2 DONE

- wing-designer 589712eに未コミット変更。Selig/Lednicerの読み込み、上下面分離、連続同一点の除去、交差・点数等の検証、inspect CLI、合成サンプルとテストを追加。正規化済みの前後縁x/c許容差は暫定±0.001。
- Ubuntuで uv sync --locked、uv run --locked wing-designer inspect examples/selig.dat（上3点、下4点）、システムpytest 7.4.4（7件）、uv build、uv run --locked python examples/check_wheel.py（7件）、git diff --check が成功。今回のWindows・CI、外部DATは未確認。親も未コミット。次は7.3。
