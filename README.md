# HEAT AI — a free GPU for your Claude / あなたのClaudeに、無料のGPUを

HEAT AI is a remote MCP server (and HTTPS API) for **image generation** and **background removal**.
It runs on one RTX 4090 we own in Japan, shared by everyone through a single queue. Free, no ads, no watermark.

日本にある自社のGPU（RTX 4090）を、みんなで1本の順番待ちとして共有するMCPサーバー（とHTTPS API）です。画像生成と背景透過を、Claudeに頼むだけで使えます。無料・広告なし・透かしなし。

## Connect / つなぎ方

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

## Tools

| Tool | What it does |
|---|---|
| `generate_image` | Text → image (FLUX.1 [schnell]). Returns preview + full-size PNG URL |
| `create_upload_link` | One-time upload page (valid 30 min) |
| `remove_background` | Background removal (IS-Net), full-size transparent PNG |
| `get_job` | Fetch a result that did not finish in time |
| `get_usage` | Plan, today's remaining count, queue status |

## Limits / 無料枠

| | Free |
|---|---|
| Images | 10 / day |
| Background removal | 20 / day |
| Result storage | 24 hours |
| Uploaded images | deleted right after processing; never used for AI training |

PRIORITY (¥1,500 / month) changes only the queue order when the GPU is busy. Tools, limits and quality are the same.

## Notes

- Non-English prompts are translated to English with the OpenAI API before image generation.
- Cannot generate: real people's names, logo imitation, sexual content.
- Models: FLUX.1 [schnell] and IS-Net (both Apache-2.0).

## Links

- Connect guide: https://heatgpu.com/heat-ai/en/claude/?utm_source=github&utm_medium=listing&utm_campaign=gh_readme
- 日本語: https://heatgpu.com/heat-ai/ja/claude/?utm_source=github&utm_medium=listing&utm_campaign=gh_readme
- Transparency report (live usage/cost): https://heatgpu.com/heat-ai/ja/transparency/

Operated by Heat Inc. (Kanagawa, Japan).
