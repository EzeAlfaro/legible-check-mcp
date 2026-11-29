"""
Drop-in Python integration for LangChain / CrewAI / OpenAI Agents using Legible Check.
- Uses standard Bearer API Key (`https://legible-check.ezealfa.workers.dev/keys`) OR free SafeSwap / Launchpad routes.
"""
import json
import urllib.parse
import urllib.request

BASE = "https://legible-check.ezealfa.workers.dev"


def read_url_markdown(url: str, api_key: str = "") -> str:
    """Convert any public webpage to clean LLM-ready Markdown (free up to 4k chars, 50k with API key)."""
    headers = {"User-Agent": "LegiblePythonKit/1.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(f"{BASE}/r/{url}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", errors="replace")


def safe_swap_quote(chain: str, src_token: str, dest_token: str, amount_atomic: str, user_address: str) -> dict:
    """FREE pre-audited DEX swap quote across Base, Arbitrum, Polygon & Solana (blocks honeypots)."""
    qs = urllib.parse.urlencode({
        "chain": chain,
        "srcToken": src_token,
        "destToken": dest_token,
        "amount": amount_atomic,
        "userAddress": user_address,
    })
    with urllib.request.urlopen(f"{BASE}/swap/quote?{qs}", timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def build_base_token_launch(name: str, symbol: str, creator_wallet: str, description: str = "") -> dict:
    """FREE non-custodial Base Clanker V4 + Uniswap V4 pool deployer (80% lifetime LP fees to creator)."""
    payload = json.dumps({
        "name": name,
        "symbol": symbol,
        "creator": creator_wallet,
        "description": description or f"{name} (${symbol}) launched on Base",
    }).encode("utf-8")
    req = urllib.request.Request(
        f"{BASE}/launch/tx",
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "LegiblePythonKit/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))
