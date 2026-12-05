# 最初の開発手順（Phase 0）

このファイルは人間向け。既存リポジトリ・設定を消さない。まず手元のWindowsまたはUbuntuだけで始めてよい。もう一方は後で同じ手順を確認する。初回はモータ・ESP32・加熱回路を接続する必要はない。

## STEP 1: 文書配置

ZIPを展開し、自分で選んだ作業場所の `HotWire_CNC_workspace/hotwire-cnc/` に置く。外側にGitを作らない。Windowsの例は `C:\Users\<user>\HotWire_CNC_workspace`、Ubuntuは `~/HotWire_CNC_workspace`。ZIPに含まれるhotwire-cncフォルダを移動する。

すでに親リポジトリがあるなら新規初期化せず、既存のclone先に文書を選択的にコピーし、既存の進捗・試験記録は維持する。`git diff`で差分確認する。

## STEP 2: Gitとuvを準備

既にあるツールを再インストールする必要はない。まず `git --version` と `uv --version` を実行。未導入の場合だけ以下を使用。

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

公式インストーラの出所・内容を確認してから実行する。ターミナルを開き直し、両OS共通で確認する。

```sh
git --version
uv --version
uv python install 3.12
uv python find 3.12
uv run --no-project --python 3.12 python --version
```

親リポジトリで仮想環境の動作を確認する場合は `uv venv --python 3.12` で `.venv` を作成する。Ubuntuでは `source .venv/bin/activate`、Windows PowerShellでは `.\.venv\Scripts\Activate.ps1` で有効化できる。`.venv` は各PCで作成する。Pythonパッケージの開発はPhase 3から始める。

## STEP 3: GitHubで親リポジトリを準備（タスク0.1）

`hotwire-cnc` を作成する。既存ならそれを使用。新規作成時はREADME等の自動生成をしない。公開範囲はユーザーが決定し、未決定ならPrivateを暫定候補とする。公開前にライセンスと再配布可能なデータの範囲を確認する。ライセンス未決定のまま公開許諾を仮定しない。

Description: 自作4軸電熱線CNCの機械・回路・ソフトウェア設計、開発管理、システム統合および配布を行うリポジトリ。

## STEP 4: 初回コミットとpush

ターミナルで文書を配置したhotwire-cncフォルダを開く。`git config --get user.name` / `git config --get user.email` で設定確認。必要な場合だけGitのユーザー名・メールを設定する。メール公開を避けたい場合はGitHubのnoreplyアドレスを利用する。

新規の空リポジトリの場合:

```sh
git init -b main
git status
git add .
git diff --cached --stat
git commit -m "docs: establish hotwire CNC project baseline"
git remote add origin https://github.com/OWNER/hotwire-cnc.git
git push -u origin main
```

OWNERを自分のアカウント/組織に置換。認証はGit Credential ManagerやSSH等を利用し、秘密情報を文書に書かない。push前に公開範囲と差分を確認する。GitHub側に既存コミットがある場合はcloneして編集する（強制pushしない）。

## STEP 5: Codexを起動

VS Code等で親 `hotwire-cnc` を開き、Codexに次を依頼する。

```text
AGENTS.md、README.md、ROADMAP.md、DEVELOPMENT_STATUS.md、
docs/SYSTEM_SPEC.md、docs/FIRST_STEPS.md、docs/DEVELOPMENT_GUIDE.md を確認してください。
Phase 0のタスク0.1について、現在のGit状態・文書構成・リモート設定を確認し、
完了条件を満たした項目と未確認事項を区別して記録してください。
次の未完了タスクを1つ提案してください。今回は後続の実装を行わず、
私の許可なくコミット、push、子リポジトリ作成、実機操作を行わないでください。
```

Codexが参照できない兄弟リポジトリは、後で必要になった時にワークスペースへ追加する。Codexが実際に実行したコマンドと人間が実行した結果を区別する。

## STEP 6: Phase 0を完了してPhase 1へ

文書確認(0.2)、設計レビュー(0.3)、両OS環境確認(0.4)、リポジトリ管理(0.5)、Git運用(0.6)、既存CAD/部品棚卸し(0.7)。ライセンス・リモートURL・採用ツール版等を記録する。親の `repositories.yaml` の自身のrevisionは自己参照するコミット内で無理に固定せず、リリースタグや外部マニフェストから追跡する。

その後に `hotwire-cnc_firmware` を作成し、ESP-IDFのバージョンを選定する。最初の実機確認は駆動/加熱電源を接続しないESP32単体のHello World。GPIO・タイマと順番に進める。後続のCAM/GUIリポジトリは今は作らない。

詳細: [DEVELOPMENT_GUIDE.md](DEVELOPMENT_GUIDE.md)、[CODEX_WORKFLOW.md](CODEX_WORKFLOW.md)、[../ROADMAP.md](../ROADMAP.md)。
