# Heat MCP servers for Claude / Claudeに、仕事道具を。

Heat Inc. (Kanagawa, Japan) runs two remote MCP servers. Nothing to install: add a URL to Claude or any MCP client. They have separate sign-ups and separate free terms.

Heat株式会社が運営する、Claudeにつなぐツールです。入れる物はなく、URLを足すだけで使えます。2つあり、登録と無料の条件は別々です。

| | [Heat AI](#heat-ai) | [Heat GPU Cloud](#heat-gpu-cloud) |
|---|---|---|
| Endpoint | `https://api.heatgpu.com/heat-ai/mcp` | `https://api.heatgpu.com/mcp` |
| What it does | Images, background removal, transcription, subtitles, document reading | 190+ tools: images and video, PDF / Excel / CSV, matching and calculations, Japanese company, law and school data, 3D and CAD, warehouse, manufacturing and delivery |
| Sign in | Email (6-digit code) | API key (`hgc_…`) |
| Free terms | 10 images, 20 background removals, 3 transcriptions, 3 subtitle jobs and 20 documents a day | ¥500 of credit (100 images), once per person, valid 14 days, no card. Many tools are free |

## Heat AI

Heat AI is a remote MCP server (and HTTPS API) for **image generation**, **background removal**, **transcription**, **subtitles** and **document reading**.
It runs on one RTX 4090 we own in Japan, shared by everyone through a single queue. Free, no ads, no watermark.

日本にある自社のGPU（RTX 4090）を、みんなで1本の順番待ちとして共有するMCPサーバー（とHTTPS API）です。画像生成・背景透過・文字起こし・字幕・文書の読み取りを、Claudeに頼むだけで使えます。無料・広告なし・透かしなし。

### Connect / つなぎ方

MCP endpoint (Streamable HTTP):

```
https://api.heatgpu.com/heat-ai/mcp
```

- **claude.ai / Claude Desktop**: Settings → Connectors → add custom connector → paste the URL. Log in with your email (6-digit code sent by email, no password).
- **Claude Code**:

```bash
claude mcp add --transport http heat-ai https://api.heatgpu.com/heat-ai/mcp
```

Then run `/mcp`, pick `heat-ai`, and log in.

- **Clients that can't open a login page**: issue a key (`hai_…`) in the dashboard and send it as `Authorization: Bearer hai_…`.

### Tools

| Tool | What it does |
|---|---|
| `generate_image` | Text → image (FLUX.1 [schnell]). Returns preview + full-size PNG URL |
| `create_upload_link` | One-time upload page (valid 30 min). `kind`: image / media / document |
| `remove_background` | Background removal (IS-Net), full-size transparent PNG |
| `transcribe` | Audio / video → text (Whisper large-v3), up to 2 hours and 300 MB |
| `make_subtitles` | SRT / VTT files and a subtitled video, up to 30 minutes |
| `read_document` | PDF / Word / PowerPoint / Excel → Markdown and JSON, up to 30 MB. Scanned-only files can't be read |
| `get_job` | Fetch a result that did not finish in time |
| `get_usage` | Plan, today's remaining count, queue status |

### Limits / 無料枠

| | Free |
|---|---|
| Images | 10 / day |
| Background removal | 20 / day |
| Transcription | 3 / day |
| Subtitles | 3 / day |
| Document reading | 20 / day |
| Result storage | 24 hours |
| Uploaded files | deleted right after processing; never used for AI training |

Two plans: Free and PRIORITY. The only difference is queue order when the GPU is busy. Tools, limits and quality are the same.

### Notes

- Non-English prompts are translated to English with the OpenAI API before image generation.
- Cannot generate: real people's names, logo imitation, sexual content.
- Transcription, subtitles and document reading run on our own GPU and servers and are not sent to other AI services.
- Models: FLUX.1 [schnell] and IS-Net (both Apache-2.0), Whisper large-v3 (MIT).

### Links

- Connect guide: https://heatgpu.com/heat-ai/en/claude/?utm_source=github&utm_medium=listing&utm_campaign=mau_gh_1224
- 日本語: https://heatgpu.com/heat-ai/ja/claude/?utm_source=github&utm_medium=listing&utm_campaign=mau_gh_1224
- Transparency report (live usage/cost): https://heatgpu.com/heat-ai/ja/transparency/
- Glama: https://glama.ai/mcp/connectors/com.heatgpu/heat-ai

## Heat GPU Cloud

One account and one balance across a web console, an HTTPS API and MCP. All tools with prices (Japanese): https://heatgpu.com/tools/?utm_source=github&utm_medium=listing&utm_campaign=gh_readme

1つのアカウントと残高で、画面・API・MCPのどれからでも使えます。

### Connect / つなぎ方

1. Register and fill in your user info (country of residence and terms): https://heatgpu.com/connect/?utm_source=github&utm_medium=listing&utm_campaign=gh_readme
2. Issue a key (`hgc_…`) in the console. It is shown only once.
3. Run this in your terminal (Claude Code):

```bash
claude mcp add --transport http heat-gpu https://api.heatgpu.com/mcp \
  --header "Authorization: Bearer hgc_YOUR_KEY"
```

For Claude Desktop and claude.ai, see the docs (Japanese): https://heatgpu.com/docs/

### Tools

| Group | Tools |
|---|---|
| Images, video, audio / 画像・動画・音声 (22) | `generate_image` `product_images` `make_video` `transcribe_audio` `subtitle_video` `make_narration` `dub_video` `cut_shorts` `image_variants` `image_batch_finish` `analyze_frame` `compare_frames` `video_fit_size` `video_silence_cut` `video_frames` `image_cutout` `product_background_batch` `subtitle_build` `subtitle_translate` `video_reframe` `video_highlights` `meeting_minutes` |
| PDF, Excel, CSV / 書類と表 (9) | `pdf_assemble` `excel_consolidate` `csv_reencode` `pdf_table_extract` `pdf_fit_size` `pdf_stamp` `pdf_redact` `catalog_structure` `invoice_extract` |
| Matching and calculations / 照合・比較・計算 (14) | `payment_reconcile` `invoice_duplicate_check` `quote_invoice_diff` `table_diff` `pdf_visual_diff` `contract_compare` `records_deduplicate` `list_japan_holidays` `check_business_day` `calc_consumption_tax` `calc_withholding_tax` `calc_payment_date` `check_invoice_number` `rules_and_limits` |
| Company, law and school data / 会社・法令・学校のデータ (14) | `company_match_batch` `company_enrich` `data_domains` `data_search` `data_get` `law_search` `law_get` `school_search` `school_get` `houjin_search` `houjin_get` `sales_lead_list` `company_compare` `address_resolve` |
| 3D and CAD / 3D・CAD (9) | `render_blender` `mesh_stats` `convert_mesh` `estimate_dimensions` `verify_against_measurement` `process_point_cloud` `drawing_extract` `drawing_diff` `bom_extract` |
| Sites and measurement / サイト・計測 (14) | `utm_build` `check_url` `check_links` `check_file` `make_report` `qr_batch` `social_metrics` `ads_report` `search_position_track` `gsc_opportunities` `seo_metadata_audit` `web_image_audit` `sitemap_build` `site_change_diff` |
| Warehouse / 倉庫・在庫 (35) | `wms_*`: receiving, stock, picking, shipping, stock counts, barcodes, CSV import and export |
| Manufacturing, quality, delivery / 製造・品質・配送 (71) | `mes_*` production (21), `qms_*` quality (19), `eam_*` equipment (18), `tms_*` delivery (12), `inspection_review` |
| Account and files / 残高・ファイル (5) | `get_job` `get_balance` `list_menu` `create_upload_link` `list_uploads` |

- `check_invoice_number` checks the format only, not whether the number is registered.
- `render_blender` is not open yet.

### Try asking / 頼み方の例

- 「Heatで、白い大理石の上の香水瓶の画像を作って」
- 「入金の一覧と請求の一覧を突き合わせて、合わない行だけ表にして」
- 「著作権の法令を検索して、上位3件を表で教えて」
- 「12月17日の請求書、月末締め翌月末払いだと支払日はいつ？」
- 「このSTLの寸法と体積を測って」

### Price / 料金

- Images: ¥5 each, tax included. Failed jobs are refunded automatically.
- Free credit: ¥500 (100 images) after you register and fill in your user info. Once per person, valid 14 days, no card needed.
- Other prices are per tool, on the tools page above. `list_menu` returns the same list to Claude.

登録して利用者情報を入れると、¥500分（画像100枚）が無料です。1人1回・14日間有効・カード登録は不要です。

Prompts written in Japanese are translated to English by an external AI service, so leave out personal or confidential information.

### GPU marketplace / GPUの売り場

Pick a machine and make images one at a time. Heat's own RTX 4090 (24GB) is free with a Heat ID whose email is verified. One job at a time (you can wait in the queue). Only when it is busy, images past 10 in a day are accepted after a short wait.

機械を選んで、画像を1枚から作れます。Heat の RTX 4090 は、メールの確認が済んだ Heat ID なら無料です。同時に1件まで（並んで待つのはできます）。混んでいる時だけ、その日に10枚を超える分は、少し待ってからの受付になります。

https://heatgpu.com/market/gpu/?utm_source=github&utm_medium=listing&utm_campaign=gh_readme_market

## HEAT Data / 公的データのサイト

A separate site where we organize Japan's public data with the source written on every page. Open to anyone without signing up: https://data.heatgpu.com/?utm_source=github&utm_medium=listing&utm_campaign=gh_readme

Holding a huge number of records is not the goal. We care about accuracy, about showing when each number is from, and about a source you can check. Not guaranteed by the government. Found a mistake? https://data.heatgpu.com/report/

日本の公的なデータを、出どころと時点を書いて、誰でも登録なしで見られるようにしています。件数を持つことが目的ではありません。正確さと、いつの時点のデータか分かること、出どころを確かめられることを大事にしています。政府が保証するものではありません。間違いを見つけたら、上のページから知らせてください。

Operated by Heat Inc. (Kanagawa, Japan).
