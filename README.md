# Heat MCP servers for Claude / Claudeに、仕事道具を。

Heat Inc. (Kanagawa, Japan) runs two remote MCP servers. They have separate sign-ups and separate free terms.

Heat株式会社が運営する、Claudeにつなぐツールです。2つあり、登録と無料の条件は別々です。

| | [Heat GPU Cloud](#heat-gpu-cloud) | [HEAT AI](#heat-ai) |
|---|---|---|
| Endpoint | `https://api.heatgpu.com/mcp` | `https://api.heatgpu.com/heat-ai/mcp` |
| What it does | Images, Japanese law and school search, tax and due-date math, site checks, 3D files | Images, background removal, transcription, subtitles, document reading |
| Free terms | ¥500 of credit (100 images), once per person, valid 14 days, no card | 10 images, 20 background removals, 3 transcriptions, 3 subtitle jobs and 20 documents a day |

## Heat GPU Cloud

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
| Images / 画像生成 | `generate_image` `get_job` `get_balance` `list_menu` |
| Billing math / 請求・支払計算 | `calc_consumption_tax` `calc_withholding_tax` `calc_payment_date` `check_business_day` `list_japan_holidays` `check_invoice_number` |
| Japanese law / 法令検索 | `law_search` `law_get` |
| Schools in Japan / 学校検索 | `school_search` `school_get` |
| Public data / データ検索 | `data_domains` `data_search` `data_get` |
| Photo and site checks / 画像・サイト点検 | `analyze_frame` `compare_frames` `check_url` `check_links` `check_file` `make_report` |
| 3D files / 3Dデータ | `mesh_stats` `convert_mesh` `estimate_dimensions` `verify_against_measurement` `process_point_cloud` |

`check_invoice_number` checks the format only, not whether the number is registered.

### HEAT Data / 公的データのサイト

We also run HEAT Data, a site where we organize Japan's public data with the source written on every page: https://data.heatgpu.com/

We are not trying to simply hold a huge number of records. We care about accuracy, about showing when each number is from, about a source you can check, and about pages anyone can open without signing up. A station page whose line no longer exists says so in its first sentence, so an old number is not read as today's.

日本中の公的なデータを集めています。ただ、件数を持つことが目的ではありません。正確さ、いつの時点のデータか分かること、出どころが確かなこと、誰でもすぐ見られること。データの量だけではなく、質でも勝負します。

Today: law amendment histories 3,015 / schools 51,518 (FY2023 edition) / station ridership 7,778 stations (up to FY2024) / land prices for 1,558 municipalities (2026) / companies 35,980. Not guaranteed by the government. Found a mistake? https://data.heatgpu.com/report/

### Try asking / 頼み方の例

- 「Heatで、白い大理石の上の香水瓶の画像を作って」
- 「著作権の法令を検索して、上位3件を表で教えて」
- 「このSTLの寸法と体積を測って」
- 「12月17日の請求書、月末締め翌月末払いだと支払日はいつ？」

### Price / 料金

- Images: ¥5 each, tax included. Failed jobs are refunded automatically.
- Free credit: ¥500 (100 images) after you register and fill in your user info. Once per person, valid 14 days, no card needed.
- Law and school search: 1,000 calls a day for free, resetting at 9:00 JST. Beyond that it is ¥1 per call, only if you turn it on in the console and have bought credit before.
- The billing, check and 3D tools are free for now, with daily limits.

登録して利用者情報を入れると、¥500分（画像100枚）が無料です。1人1回・14日間有効・カード登録は不要です。

Prompts written in Japanese are translated to English by an external AI service, so leave out personal or confidential information.

### GPU marketplace / GPUの売り場

Pick a machine and make images one at a time, or list the NVIDIA GPU in your own PC.

- Buy: Heat's own RTX 4090 (24GB) is free. One job at a time (you can wait in the queue). Only when it is busy, images past 10 in a day are accepted after a short wait.
- Sell: the fee is 20%, charged only when an image sells. Seller payouts have not started yet. You set the price, ¥1 to ¥500 per image. You need an NVIDIA GPU with 12GB or more of memory and 45GB of free disk.
- Sellers agree not to save or publish the prompts and images they receive.

機械を選んで、画像を1枚から作れます。自分のPCのGPUを出品することもできます。売れた時だけ、手数料20%。値段は1枚1〜500円で決められます。出品者への支払いは、まだ始まっていません。

Heat の RTX 4090 は無料です。同時に1件まで（並んで待つのはできます）。混んでいる時だけ、その日に10枚を超える分は、少し待ってからの受付になります。

https://heatgpu.com/market/gpu/?utm_source=github&utm_medium=listing&utm_campaign=gh_readme_market

## HEAT AI

HEAT AI is a remote MCP server (and HTTPS API) for **image generation**, **background removal**, **transcription**, **subtitles** and **document reading**.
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

Operated by Heat Inc. (Kanagawa, Japan).
