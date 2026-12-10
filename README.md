# AI Knowledge Studio

技術書・論文・学習メモから抜き出した文章を要約し、内容の理解を助けるWebアプリです。
利用者は「短い要約」と「詳しい要約」を選べます。

## 公開デモ

[AI Knowledge Studio を開く](https://ai-knowledge-studio-frontend-f0d0fufyfjcnb0ag.japaneast-01.azurewebsites.net/)

サンプル文章を貼り、「短い要約」か「詳しい要約」を選んで「分析する」を押します。
公開デモは Mock Provider を使い、固定のデモ応答を表示します。
入力内容に沿った要約を試すには、ローカルで Ollama を使います。

## 構成

- 公開デモ：Azure App Service の React 画面 → Azure Container Apps の FastAPI → Mock Provider
- ローカル：React 画面 → FastAPI → Ollama（`qwen2.5:1.5b`）

## 設計資料

- [要件定義](docs/requirements.md)
- [基本設計](docs/architecture.md)
- [API仕様](docs/api.md)
- [設計判断の記録（ADR）](docs/adr/)
- [運用メモ（障害時対応・ロールバック・費用確認）](docs/operations.md)
- [ローカル要約の評価結果](docs/week8-llm-evaluation.md)

## ローカルでの起動

Windows の PowerShell で実行します。Python 3.12 以上、uv、Node.js 22 系を用意し、リポジトリのルートを開きます。

### 1. FastAPI を起動する

1つ目の PowerShell で実行します。

```powershell
Set-Location .\backend
$env:SUMMARY_PROVIDER = "mock"
uv run --locked uvicorn app.main:app --reload --port 8000
```

ブラウザで [ヘルスチェック](http://127.0.0.1:8000/health) を開き、`{"status":"ok"}` が表示されることを確認します。

### 2. React の画面を起動する

FastAPI を起動したまま、別の PowerShell を開きます。リポジトリのルートから実行します。

```powershell
Set-Location .\frontend
npm.cmd ci
$env:VITE_API_BASE_URL = ""
$env:API_PROXY_TARGET = "http://127.0.0.1:8000"
npm.cmd run dev
```

ターミナルに表示された `Local` の URL をブラウザで開きます。例文を入力して「分析する」を押し、デモ用の応答と `Provider: mock` が表示されることを確認します。

### Ollama で要約する

Ollama を起動し、`ollama list` で `qwen2.5:1.5b` があることを確認します。一覧になければ `ollama pull qwen2.5:1.5b` でモデルを取得します。

FastAPI を実行中の PowerShell で `Ctrl+C` を押して停止し、同じ `backend` フォルダで次を実行します。

```powershell
$env:SUMMARY_PROVIDER = "ollama"
uv run --locked uvicorn app.main:app --reload --port 8000
```

同じ React 画面から文章を送信し、入力内容に沿った要約と `Provider: ollama` が表示されることを確認します。

### Docker Compose で Mock 版を起動する

Docker Desktop を起動し、リポジトリのルートで実行します。

```powershell
docker compose up --build
```

ブラウザで [ローカルのデモ画面](http://127.0.0.1:5174) を開き、文章を送信して `Provider: mock` が表示されることを確認します。終了するときは `Ctrl+C` を押し、リポジトリのルートで `docker compose down` を実行します。

## バックエンドのチェック

`backend` フォルダで実行します。Ollamaの起動は不要です。

```powershell
uv sync --locked
uv run --locked ruff check app tests
uv run --locked ruff format --check app tests
uv run --locked python -m pytest -q
```

`main` 向けのPRでは、GitHub Actionsでも同じチェックを実行します。
設定できる環境変数は [.env.example](.env.example) を参照してください。

## フロントエンドのチェック

PowerShell で `frontend` フォルダから実行します。

```powershell
npm.cmd ci
npm.cmd run lint
npm.cmd run build
```

`lint` はコードを静的にチェックし、`build` は型チェックを行って公開用のファイルを `dist` に出力します。`main` 向けの PR では、GitHub Actions の Frontend CI でも同じチェックが実行されます。

## Azure の費用確認

公開デモの利用状況は Azure Portal の「コスト分析」で確認します。費用の確認先や予算通知の設定、公開を終了するときの手順は [運用メモ](docs/operations.md#費用の確認) を参照してください。