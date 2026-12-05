# 開発環境・Git管理・配布ガイド

対象: Windows 11 x64 / Ubuntu 24.04 LTS x64。開発するOSは任意とし、両OSネイティブ開発を基本とする。WSL/Dockerは必須ではない。各コマンドはセットアップ例であり、本文書作成時には実行検証していない。実際のツール版は `toolchain.yaml` に記録する。

## 1. ワークスペース

```text
HotWire_CNC_workspace/          # Git管理しない
├── hotwire-cnc/                # 全体管理
├── hotwire-cnc_firmware/       # Phase 1
├── hotwire-cnc_client/         # Phase 3
├── hotwire-cnc_wing-designer/  # Phase 7
├── hotwire-cnc_core/           # Phase 8
├── hotwire-cnc_cam/            # Phase 8
├── hotwire-cnc_solidworks/     # Phase 9
└── hotwire-cnc_studio/         # Phase 13
```

すべて兄弟ディレクトリとして独立管理する。外側に `.git` を作らない。初期は親のみ、必要なPhaseで子を作る。親には `mechanical/`（SolidWorks、図面、STL、BOM）、`electronics/`（KiCad、配線、BOM）、`config/`（機械・電気・材料設定）、`scripts/`（統合用）、`experiments/`、`integration_tests/`、`.github/workflows/` を必要に応じて追加する。

## 2. Phase 0の開始方法

GitHubに空の `hotwire-cnc` リポジトリを作成する場合は、README等を自動作成しない。すでにリポジトリがある場合はそちらをcloneし、文書をコピーして差分を確認する。既存ファイルを上書きしない。

新規の場合、展開した `hotwire-cnc/` をワークスペース内に置き、ターミナルでそのディレクトリへ移動する。Gitのユーザー名・メール・認証を準備し、ライセンスと公開範囲を決めてから次を実行する。

```sh
git init -b main
git status
# 内容と公開範囲を確認してから
git add .
git commit -m "docs: establish system specification and development roadmap"
git remote add origin https://github.com/OWNER/hotwire-cnc.git
git push -u origin main
```

`OWNER` は自身のアカウント/組織に置換する。既存Gitリポジトリでは `git init`・remote追加を繰り返さない。公開する前にライセンス、個人情報、CAD/購入部品データの再配布可否を確認する。

## 3. 開発環境

| ツール | 導入Phase | 管理方針 |
|---|---|---|
| Git / VS Code | 0 | 両OS、エディタは任意 |
| uv / Python 3.12 | 0 | 正確な検証版・依存ロックを記録 |
| ESP-IDF / CMake / ESPツールチェーン | 1 | 公式手順で導入、同一IDF版を採用 |
| KiCad | 1 | ファイル形式・版を記録 |
| SolidWorks | 必要時（CAD連携9） | Windowsのみ、PCソフトの必須依存にしない |
| Node.js / npm | 13 | LTS系候補、採用版を固定 |
| PyInstaller | 13–14 | アプリ依存とともに固定、OS別ビルド |
| pywebview | 15（任意） | 評価後に採用、V1.0では不要 |

### 3.1 共通PC環境

Git、uvを公式手順で導入する。例:

Windows PowerShell:
```powershell
winget install --id Git.Git -e
winget install --id astral-sh.uv -e
```

Ubuntu Bash:
```bash
sudo apt update
sudo apt install git curl
curl -LsSf https://astral.sh/uv/install.sh | sh
```

インストールスクリプトを実行する前に公式配布元と内容を確認する。PATH反映後、両OS共通:

```sh
git --version
uv --version
uv python install 3.12
uv python find 3.12
```

手元のOSで先に作業を進め、もう一方のOSでの環境確認は別に記録する。採用する正確なPythonパッチ版とuv版は両OSで動作を確認し、`toolchain.yaml` と各パッケージの `.python-version` 等に反映する。

### 3.2 ファームウェア環境（Phase 1）

EspressifのESP-IDF公式セットアップ手順を使う。検証済みIDF版の環境を有効化し、PCアプリ用uv環境とは混ぜない。各サンプルは独立ビルドできるESP-IDFプロジェクトとし、共通 `components/` を参照する。`sdkconfig.defaults`、`idf_component.yml`、外部コンポーネントのロック（採用時）、board設定をGitに保存。

```sh
idf.py --version
idf.py set-target esp32s3
idf.py build
# 安全な書き込み条件を確認し、ポートを実機に合わせて指定
idf.py -p <PORT> flash monitor
```

WindowsではCOM番号、Ubuntuでは `/dev/ttyACM*` または `/dev/ttyUSB*` 等を確認する。書き込み・通電・運転はユーザーの明示操作と安全条件確認の後に実施。最初はMCU単体（駆動・加熱電源なし）のhello_worldから開始する。

### 3.3 Pythonパッケージ（Phase 3以降）

各リポジトリは `pyproject.toml`, `uv.lock`, `.python-version`, `src/`, `tests/`, `examples/`, README, AGENTS, LICENSE, CIを持つ。配布名は `hotwire-cnc-client` 等のハイフン区切り、import名は `hotwire_cnc_client` 等のアンダースコア区切り。実際の公開名は重複調査後に決定する。

新規パッケージの初期化例（名前は対象に置換、既存ファイルがない場所で行う）:

```sh
uv init --lib --name hotwire-cnc-client --python 3.12
uv add pyserial
uv add --dev pytest
uv lock
```

生成された構成・ビルドバックエンドを確認し、必要なら `src/` 構成へ整理する。パッケージ作成後は、WindowsとUbuntuの各クローンで以下の共通コマンドを実行する。`uv sync --locked` で `pyproject.toml` と `uv.lock` に基づくローカルの `.venv` を再現する。

```sh
uv sync --locked
uv run pytest
uv build
```

個別リポジトリの依存は通常のバージョン制約として `project.dependencies` に記述。開発初期は内部パッケージのコミット固定ソースまたはwheelを利用する。兄弟リポジトリを同時編集するときは親の統合開発用プロジェクトでローカルeditable参照を行う（例: 専用pyproject内の `[tool.uv.sources]`）。子リポジトリに個人PCのパス設定をコミットしない。リリース用はソース参照のない依存メタデータと解決可能なwheelを別環境で検証する。内部パッケージが未公開なら統合ビルド用wheelhouseを用意する。

### 3.4 USB・OS差

pyserialで列挙し、VID/PID・シリアル番号だけでなく装置のプロトコルIDを確認する。自動接続時にも別機器へ移動命令を送らない。Ubuntuでポートアクセスが拒否される場合は所属グループを確認し、必要な場合のみ `sudo usermod -aG dialout "$USER"` を実行し再ログインする。WindowsはUSB変換ICに応じたドライバが必要な場合がある。常時root実行・無差別な権限緩和は行わない。

パスはpathlib、ユーザーデータ保存先はplatformdirs等。日本語・空白のあるパス、改行差、UTF-8、ファイルの相対参照をテストする。絶対パスを共有設定に書かない。

### 3.5 GUI（Phase 13）

React/TypeScript/ViteとFastAPIを独立開発し、Node.js版とpackage-lock.jsonを固定する。配布時は `npm ci` / `npm run build` の静的成果物をFastAPIから配信し、Node.jsランタイムを不要にする。localhost（127.0.0.1）へ限定し、制御APIは信頼できる同一オリジン/セッションだけに許可する。複数タブからの操作競合を防ぎ、ブラウザの終了に安全停止を依存させない。外部CDNを不要にする。

サーバー起動/終了と表示方式を分離する。ブラウザが標準で、専用ウィンドウはPhase 15の候補。詳細は [GUI_ARCHITECTURE.md](GUI_ARCHITECTURE.md)。

## 4. Git運用

- `main`: 確認済みの状態。`feature/<task-id>-<name>`、`fix/<name>`、`experiment/<name>` は作業用途。
- タスク開始時に `git status --short --branch` で現在のブランチと未コミット変更を確認する。機能追加は `feature/<task-id>-<name>`、不具合修正は `fix/<name>` を使い、変更・確認・文書更新をタスク単位でまとめる。レビューと必要な回帰試験を終え、未実施項目を記録してから `main` に統合する。
- 親の `repositories.yaml` は存在・URL・固定SHAを記録する。初期テンプレートの `null` は未確定、または親自身のrevisionのように自己参照を避ける項目を示す。親自身のrevisionは自己参照を避けるため `null` で管理する。
- Gitタグは各リポジトリで独立した版を持つ。親のリリース時に組み合わせを固定する。正式リリースのマニフェストにSHA、依存解決結果、プロトコル、スキーマ、基板rev、ツールチェーン、ハッシュを残す。
- GitHub Issuesは必要に応じてタスク記録に使う。進捗の正本は親 `ROADMAP.md` と `DEVELOPMENT_STATUS.md`。試験結果は `experiments/` や子の `tests/` に保存。
- 大容量CADはGit LFSを検討。試験の巨大生データは外部保存し、取得方法・ハッシュを記録する。配布バイナリは通常のGitコミットではなくReleasesへ。

### 4.1 リポジトリの取得と状態確認

親リポジトリで次を実行する。初回はuvが固定版のPyYAMLを取得する。

```sh
uv run --script scripts/repositories.py status
uv run --script scripts/repositories.py clone
```

`status` はローカルのブランチ、HEAD、未コミット変更を表示し、指定されたコミットSHAとHEADを照合する。`clone` はURLが設定された未取得の子だけを親の隣に取得する。revisionの指定があればそのコミットをチェックアウトし、指定がなければリモートの既定ブランチを使う。既存のパスはそのまま保持する。

## 5. テストとCI

Phase 1以降、作成したリポジトリごとにGitHub Actionsを導入し、プルリクエストと `main` 更新時に対応する検査を実行する。

| 対象 | 自動検査 |
|---|---|
| PCパッケージ | WindowsとUbuntu 24.04の各ジョブで、採用したPython・uv版とロックファイルを使い、`uv sync --locked`、`uv run pytest`、`uv build` を実行する。OS別に結果を確認する |
| ファームウェア | 固定したESP-IDF版で対象ボード向けのビルドを実行する。純粋な補間・計算ロジックはホストで試験できるように分離する |

実機試験は [実験ログのテンプレート](../templates/EXPERIMENT.md) を使い、該当する [試験ゲート](SAFETY.md#3-試験ゲート)、構成、事前に決めた合格基準、実測値を記録する。記録は親の `experiments/` に置き、進捗文書から参照する。実施していない項目は「未実施」と記録する。

テスト階層: 純粋関数 → モジュール → 模擬通信 → FWビルド → 実機低リスク単体 → 非加熱統合 → 有人加工。機械・回路を変更した場合は該当下位ゲートから再評価。GUIを変更しても下位APIの動作を維持する。

## 6. 配布フロー（Phase 13–14）

開発ソースを二重管理しない。CIから各OS用のPyInstaller onedir成果物を生成する。Windows上でWindows版、Ubuntu 24.04上でUbuntu版をビルドする。各ビルドでは固定した依存関係から仮想環境を再現し、PyInstallerでPythonランタイムと実行時依存を含む成果物を生成する。Windowsインストーラにはこの成果物を収録する。対応OSのクリーン環境で起動・オフライン動作・USB接続を確認する。

配布物: OS別アプリ、FW書き込み用バイナリ/ブートローダ/パーティション等と書き込みマニフェスト、機械設定テンプレート、サンプル、マニュアル、ライセンス/NOTICE、version manifest。機械・回路設計データとSolidWorksマクロは別アーカイブでもよい。サンプル翼型は再配布権限を確認する。設定テンプレートを無条件に実機へ適用しない。

WindowsはZIP展開後のEXEダブルクリックを初期目標とし、正式版はインストーラ/ショートカットを整備（Inno Setup候補）。Ubuntuはtar.gzとユーザー領域への .desktop 登録手順または登録ツールを用意。固定絶対パスを配布せず、実インストール先から生成する。署名・OSの警告・必要ランタイムの扱いは配布前に明記する。

リリースを公開する前に、固定SHA・ハッシュ・ライセンス・対応HW/OS・既知の制約・必要なUSBドライバを確認。親Releasesを利用し、必要な場合のみ `hotwire-cnc_distribution` を追加する。一般ユーザーにはGit/uv/Python/Node.js/ESP-IDFを要求しないことを目標とする。

## 7. 公式資料（実装時の確認先）

- uv: https://docs.astral.sh/uv/
- ESP-IDF: https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/get-started/index.html
- pyserial: https://pyserial.readthedocs.io/
- PyInstaller: https://pyinstaller.org/en/stable/
- pywebview（将来候補）: https://pywebview.flowrl.com/guide/installation
- uv導入: https://docs.astral.sh/uv/getting-started/installation/
- GitHub Actions: https://docs.github.com/actions
- KiCad: https://docs.kicad.org/
- SolidWorks Help: https://help.solidworks.com/

リンク先の最新版を無条件採用するのではなく、使用する固定バージョンに対応する文書・部品データシートを確認する。
