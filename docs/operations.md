# AI Knowledge Studio 運用メモ

## 公開デモの動作確認

1. [公開ページ](https://inusyun.github.io/ai-knowledge-studio/)を開く。
2. 「キャッシュはデータを再利用する仕組みです。」と入力し、「短い要約」を選んで「分析する」を押す。
3. 「これはデモ用の応答です。」「Provider: mock」と、AIが生成した要約ではない旨の案内が表示されることを確認する。

## バックエンドを前の版に戻す

1. GithubのActionsで、以前に公開画面からの動作確認に成功したデプロイを開く。
2. `Update the backend image`のログで、`Image`ランの末尾にある`sha-...`を控える。
3. `Deploy backend to Azure Container Apps`の`Run workflow`を開く。
4. ブランチに`main`を選び、控えたイメージタグを入力して実行する。
5. 実行が完了したら、`Update the backend image`の`Image`ランが指定したタグになっていることを確認する。
6. Azureの公開画面で「分析する」を押し、`Provider: mock`とデモの案内が表示されることを確認する。

Week 6の練習では`sha-efdba6f`から`sha-1f47f97`に切り替え、確認後に`sha-efdba6f`に戻した。

## 費用の確認

Azure Portalの「コスト管理」で、Azure for Studentsの利用状況と月次予算を確認する。予算は通知用で、予算額に達してもリソースは稼働し続ける。

## デモの公開を終了する

1. GitHubの **Settings → Pages** で、公開URLの横にあるメニューから **Unpublish site** を選ぶ。[GitHub公式の公開停止手順](https://docs.github.com/ja/pages/getting-started-with-github-pages/unpublishing-a-github-pages-site)
2. Azureのデモ用リソースグループに含まれるリソースを確認する。

   ```powershell
   az resource list --resource-group rg-ai-knowledge-studio-demo --output table
   ```

3. 一覧に削除してよいデモ用リソースだけがあることを確認したら、リソースグループを削除する。グループ内のリソースも一緒に削除される。[Microsoft Learnのリソースグループ削除手順](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/delete-resource-group)

   ```powershell
   az group delete --name rg-ai-knowledge-studio-demo
   ```

## Bicepの再適用で確認したこと

既存のContainer Apps環境にログ保存先 `none` を再適用したところ、Azureの検証で拒否された。公開デモのCORS設定は `az containerapp update --set-env-vars` を使ってFastAPIのコンテナアプリに反映し、公開ページからMock応答が返ることを確認した。
既存環境でFastAPIだけを更新する場合は、実行環境のIDを `infra/container-app.bicep` に渡す。`az deployment group what-if` で、アプリは `Nochange`、実行環境は `Ignore` と表示されることを確認した。