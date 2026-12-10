# AI Knowledge Studio 基本設計

[画面（React）] → [API（FastAPI）] → [要約Service] → [Provider]

## 短い要約を頼んだときの流れ

1. 画面は、入力された文章と要約モード `short` をAPIに送る。
2. APIは、文章の前後の空白を除き、本文が 1〜5000文字 で、モードが short または detailed かを確認する。条件を満たせば、本文とモードを要約Serviceに渡す。
3. 要約Serviceは、モードに合わせて「短く要約してください」という指示を作り、Providerに渡す。
4. 公開デモでは Mock Provider がデモ用の結果を返す。ローカルで実LLMを使うときは Ollama Provider がOllamaに要約を依頼する。
5. 結果は Provider → 要約Service → API（FastAPI） → 画面（React） の順に戻り、画面に要約とProviderの種類が表示される。

## 公開デモの構成

```text
ブラウザ ── React の画面を取得 ──▶ Azure App Service または GitHub Pages
ブラウザ ── 要約リクエスト ──────▶ Azure Container Apps
                                  FastAPI → Mock Provider
```

- README から案内する公開画面は Azure App Service に置く。GitHub Pages にも同じ React 画面を公開できる。
- どちらの画面でも、「分析する」を押すとブラウザから同じ FastAPI にリクエストを送る。FastAPI の CORS は、両方の画面のオリジンを許可する。
- FastAPI は Japan East の Azure Container Apps（Consumption）で動く。コンテナイメージは GitHub Container Registry（GHCR）から取得する。
- 当初は、Azure for Students のリージョン制限により Static Web Apps の作成が拒否されたため、GitHub Pages で公開した。その後、Japan East の Azure App Service の Free プランでも公開できることを確認した。