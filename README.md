# MILA SCANNER

Cloudflare **Python Worker** for discovery and multi-horizon analysis of tokens across Solana and BNB.

Agents:

| Agent | Role |
|-------|------|
| **HUNTER** | Multi-source discovery. |
| **SENTINEL** | Independent market-structure **risk** screen. |
| **OVERMIND** | Independent project / narrative / community **potential** screen. |

## Endpoints

| Path | Description |
|------|-------------|
| `/` | Dashboard (HTML) |
| `/health` | Health + KV diagnostics |
| `/api/agents` | Agent registry |
| `/api/hunt?limit=12` | Full hunt + SENTINEL + OVERMIND |
| `/api/token/{address}?chain_id=sol` | Direct token pairs |

## Deploy (Cloudflare)

```bash
npx wrangler login
npx wrangler kv:namespace create MILA_CACHE
# put the id into wrangler.jsonc binding MILA_CACHE
npx wrangler deploy
```

Optional secret:

```bash
npx wrangler secret put DEXAPRIKA_API_KEY
```
