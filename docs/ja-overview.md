# 数式・タイムコード・JSONキーを壊さずに翻訳＆請求書PDFを自動検算する登録不要ツール集「KovaTools Studio」

Excel（`.xlsx`）の数式を壊さずに翻訳したい、SRT字幕のタイムコードをずらずに一括翻訳したい、あるいは請求書PDFをExcel/CSVに変換しながら消費税（インボイス制度）の端数・計算ミスを自動チェックしたい——。

既存のオンラインツールは「登録必須」「無料は1ページまで」「数式やキーが崩れる」「クラウドにファイルが残る」といった課題が多く、それらをまとめて解決する登録不要・データ非保存のWebツール群 **[KovaTools Studio](https://kovatoolsstudio.com/lang/ja)** を公開しました。

## 主な機能（全11カテゴリ・単一ファイル＆ローカル処理は無料・登録不要）

1. **請求書・銀行明細 PDF → Excel / CSV 自動監査**（https://kovatoolsstudio.com/invoice-auditor）
   - 明細抽出だけでなく、単価×数量・割引・消費税の整合性をコードで再計算し、ズレを自動検出します（内蔵サンプルで €0.20 の税額ズレを1クリック検証可能）。
2. **構造ロック翻訳（Excel / Word / PPTX / SRT / EPUB / JSON・YAML i18n）**（https://kovatoolsstudio.com/srt-translator）
   - `SUM` / `VLOOKUP` などの数式、SRTのミリ秒タイムコード、JSONのキーやプレースホルダーをコード側でロックしたまま翻訳します。
3. **完全ブラウザローカル処理（アップロードゼロ）**
   - PDF結合・分割・墨消し（https://kovatoolsstudio.com/pdf-tools）
   - 最大10万行のCSV/Excelクレンジング＆グラフ化（https://kovatoolsstudio.com/data-studio）
   - 画像一括WebP変換・SVG最適化・QR生成（https://kovatoolsstudio.com/media-tools）
4. **開発者向けワークベンチ & REST API**（https://kovatoolsstudio.com/dev-tools / https://kovatoolsstudio.com/developers）
   - Oracle/MySQL→PostgreSQL変換、5万行ログ/HARの個人情報マスキング、OpenAPI→MCPサーバー生成など。
   - 実行可能な API サンプル集（cURL / Python / Node.js）：https://github.com/hugo12358/kovatools-api-examples

## アーリーアクセス無料特典

現在アーリーアクセス期間中のため、アカウント登録・クレジットカード不要で **https://kovatoolsstudio.com/rewards** から **Proクレジット30回分** をすぐ取得できます（さらにプロモコード **`EARLYFREE`** 入力で **+30回分** 追加）。
