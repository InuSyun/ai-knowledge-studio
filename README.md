# AI Knowledge Studio

技術書・論文・学習メモから抜き出した文章を要約し、内容の理解を助けるWebアプリです。
利用者は「短い要約」と「詳しい要約」を選べます。

## 開発状況

Week 2では、FastAPIの要約APIを実装し、MockとOllamaで動作を確認しました。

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