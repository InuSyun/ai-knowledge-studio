# AI Knowledge Studio

技術書・論文・学習メモから抜き出した文章を要約し、内容の理解を助けるWebアプリです。
利用者は「短い要約」と「詳しい要約」を選べます。

## 開発状況

Week 3では、React画面から要約を依頼し、結果とエラーを表示できるようにしました。

## 動作方針

- ローカルでは、Ollama Provider を使って実LLMによる要約を試します。
- 公開デモでは、Mock Provider に固定してデモ用の結果を表示します。

## 設計資料

- [要件定義](docs/requirements.md)
- [基本設計](docs/architecture.md)
- [API仕様](docs/api.md)
- [設計判断の記録（ADR）](docs/adr/)

## ローカルでの起動

PowerShellで `backend` フォルダに移動して、APIを起動します。

```powershell
$env:SUMMARY_PROVIDER = 'mock'
uv run uvicorn app.main:app --reload
```

`http://127.0.0.1:8000/docs` で要約APIを試せます。

実LLMで試す場合は、Ollamaを起動して `qwen2.5:1.5b` を用意し、
`SUMMARY_PROVIDER` を `ollama` に設定してAPIを起動します。

[Week 2の動作確認メモ](docs/week2-verification.md)

### Docker Composeで起動する

Docker Desktopを起動し、プロジェクト直下で実行します。

```powershell
docker compose up --build
```

`http://127.0.0.1:5174`を開き、文章を入力して「分析する」を押します
デモ用の要約と`Provider:mock`が表示されます。

終了するときは`Ctrl+C`を押し、`docker compose down`を実行します。

## React画面を起動する

APIを起動した状態で、別のPowerShellを開き、’frontend’フォルダを実行します。

```powershell
npm.cmd install
$env:VITE_API_BASE_URL = ""
npm.cmd run dev
```

ターミナルに表示された`Local`のUELをブラウザで開きます。
`VITE_API_BASE_URL`が空の場合、ViteがようやくリクエストをローカルのFastAPIに転送します。

ブラウザからAPIへ直接接続する場合はあ、Viteの起動前に
`VITE_API_BASE_URL`にAPIのURLを指定し、FastAPIの起動前に
`CORS_ALLOWED_ORIGIN`にブラウザで開く画面のオリジンを指定します。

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