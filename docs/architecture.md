# AI Knowledge Studio 基本設計

[画面（React）] → [API（FastAPI）] → [要約Service] → [Provider]

## 短い要約を頼んだときの流れ

1. 画面は、入力された文章と要約モード `short` をAPIに送る。
2. APIは、文章の前後の空白を除き、本文が 1〜5000文字 で、モードが short または detailed かを確認する。条件を満たせば、本文とモードを要約Serviceに渡す。
3. 要約Serviceは、モードに合わせて「短く要約してください」という指示を作り、Providerに渡す。
4. 公開デモでは Mock Provider がデモ用の結果を返す。ローカルで実LLMを使うときは Ollama Provider がOllamaに要約を依頼する。
5. 結果は Provider → 要約Service → API（FastAPI） → 画面（React） の順に戻り、画面に要約とProviderの種類が表示される。

## Azure上の公開デモ構成

```text
ブラウザ ── Reactの画面を取得 ──▶ GitHub Pages
ブラウザ ── 要約リクエスト ────▶ Azure Container Apps（Consumption）
                └─ FastAPI → Mock Provider
```

- FastAPIの配置先はJapan Eastとした。
- ブラウザは、Reactの画面を取得した後、別URLのFastAPIに直接リクエストを送る。
- FastAPIのCORSでは、公開するReact画面のオリジンを許可する。
- FastAPIのコンテナイメージはGitHub Container Registry（GHCR）に置く。
- Azure for Studentsで許可されたリージョンとStatic Web Appsの対応リージョンが重ならなかったため、Reactの公開先にGitHub Pagesを採用した。
- FastAPIでは、GitHub Pagesのオリジン `https://inusyun.github.io` をCORSで許可する。