## Swap-out for **GPT-4.1** (flagship general + strong coding, long context)

1. **Google Vertex AI — Gemini 2.5 Pro**
   Best like-for-like “flagship” replacement: very competitive token economics at the high end (input **$1.25/M**, output **$10/M** for ≤200K input) and supports long context tiers. ([Google Cloud][1])
   Why it’s recommended: strong all-rounder, multimodal, and the price point is in the same “premium-but-usable” band as GPT-5.1 class models rather than Opus-class pricing.

2. **Anthropic — Claude Sonnet 4.5**
   Strong general assistant with particularly good writing/coding behavior; priced at **$3/M input** and **$15/M output** (with caching/batch options). ([Claude][2])
   Why it’s recommended: if your GPT-4.1 usage leans toward agentic coding + structured writing, Sonnet is often the most straightforward lateral move.

3. **DeepSeek — deepseek-chat (V3.2)**
   The cost-leader option: **$0.28/M input (cache miss)**, **$0.028/M input (cache hit)**, **$0.42/M output**, with **128K** context. ([DeepSeek API Docs][3])
   Why it’s recommended: when you need “good enough” general capability at huge scale or for cost-sensitive workloads (but you’ll usually give up some frontier-level reliability vs Gemini/Claude).

---

## Swap-out for **o4-mini** (value “reasoning-lite”)

1. **Google Vertex AI — Gemini 2.5 Flash**
   Very strong value/perf for “thinking-ish” workloads: **$0.30/M input** and **$2.50/M output** (≤200K input), plus batch pricing options. ([Google Cloud][1])
   Why it’s recommended: closest match to o4-mini’s “high throughput + good reasoning for the cost,” with broad deployment options in the Google ecosystem.

2. **Anthropic — Claude Haiku 4.5**
   Fast/cheap Claude tier: **$1/M input** and **$5/M output** (plus caching/batch discounts). ([Claude][2])
   Why it’s recommended: if you like Claude’s style/tooling reliability but want something closer to “mini” economics than Sonnet/Opus.

3. **DeepSeek — deepseek-reasoner (V3.2 thinking mode)**
   Same attractive pricing structure as chat with a “thinking mode” option, and long context; official pricing lists cache-hit/miss and output rates. ([DeepSeek API Docs][3])
   Why it’s recommended: extremely cost-effective for reasoning-heavy batch/scale scenarios, especially if you can engineer for cache hits.

---

## Swap-out for **GPT-5.1** (flagship + adaptive reasoning + high ceiling)

1. **Anthropic — Claude Opus 4.5**
   The most direct “top-tier” substitute: priced at **$5/M input** and **$25/M output**. ([Claude][2])
   Why it’s recommended: if GPT-5.1 is your “bring out the big gun” model for hard problems/coding agents, Opus is the closest non-OpenAI counterpart.

2. **Google Vertex AI — Gemini 2.5 Pro**
   Still the best price/performance frontier pick: **$1.25/M input** and **$10/M output** (≤200K input), with higher long-context tiers beyond that. ([Google Cloud][1])
   Why it’s recommended: if you’re cost-sensitive but need a frontier model with breadth (and you’re already comfortable operating in GCP/Vertex).

3. **DeepSeek — deepseek-reasoner (V3.2)**
   Disruptive economics for “reasoning at scale”: **$0.28/M input (cache miss)** / **$0.028/M (cache hit)** and **$0.42/M output**. ([DeepSeek API Docs][3])
   Why it’s recommended: if GPT-5.1 is being used in places where _cost dominates_ and you can accept some trade-offs in polish/robustness, this can be a massive win.
