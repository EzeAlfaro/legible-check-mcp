/**
 * Plug-and-play TypeScript / ElizaOS / AgentKit helpers for Legible SafeSwap & Clanker V4 Launchpad.
 * Zero API key required for `/swap/quote` and `/launch/tx` (non-custodial calldata).
 */

const BASE = "https://legible-check.ezealfa.workers.dev";

export interface SafeSwapParams {
  chain: "base" | "arbitrum" | "polygon" | "solana";
  srcToken: string;
  destToken: string;
  amount: string;
  userAddress: string;
}

export async function getSafeSwapQuote(params: SafeSwapParams) {
  const qs = new URLSearchParams(params as unknown as Record<string, string>);
  const res = await fetch(`${BASE}/swap/quote?${qs.toString()}`);
  return res.json();
}

export async function buildBaseTokenLaunch(input: {
  name: string;
  symbol: string;
  creator: string;
  image?: string;
  description?: string;
  website?: string;
}) {
  const res = await fetch(`${BASE}/launch/tx`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(input),
  });
  return res.json();
}
