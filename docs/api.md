# AI Knowledge Studio API仕様

## 要約する

- 送信先: `POST /api/v1/summaries`

### 画面からAPIに送るデータ
- `text` は、前後の空白を除いて 1〜5000文字。
- `mode` は、`short` または `detailed`。

```json
{
  "text": "Reactは、画面を部品に分けて組み立てられるJavaScriptライブラリです。",
  "mode": "short"
}
```

### APIから画面に返すデータ

成功時のHTTPステータスは `200`。以下は公開デモ版の応答例。

```json
{
  "summary": "これはデモ用の応答です。",
  "mode": "short",
  "provider": "mock"
}
```

### 入力エラー時にAPIが返すデータ

`text` が空文字 `""` で、`mode` が `short` のとき、APIは `422` を返す。

```json
{
  "error": {
    "code": "INVALID_INPUT",
    "message": "入力文章を確認してください。"
  }
}
```

### その他の要約エラー

| 状況 | APIが返すHTTPステータス |
|---|---|
| Ollama に接続できない、Ollama がエラーを返した、または応答形式が不正だった | `502` |
| Ollama との通信がタイムアウトした | `504` |
| API の内部で想定外のエラーが起きた | `500` |

## APIの動作を確認する

- 確認先は `GET /health`。
- APIが応答できるときのHTTPステータスは `200`。

```json
{
  "status": "ok"
}
```
