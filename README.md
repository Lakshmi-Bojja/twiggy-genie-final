# Twiggy Genie
Order food from any AI assistant over MCP, plus Genie web chat using same tools.

## Live links
- Live app: https://twiggy-genie-final.onrender.com
- MCP endpoint: https://twiggy-genie-final.onrender.com/mcp
- GitHub: https://github.com/Lakshmi-Bojja/twiggy-genie-final

## Run in VS Code
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
Open http://localhost:8000

## Test token (required contract)
Deployed:
```bash
curl -X POST https://twiggy-genie-final.onrender.com/api/eval/token -H "Content-Type: application/json" -d "{\"diet\":\"veg\",\"allergens\":[\"peanut\"],\"city\":\"Hyderabad\",\"budget\":500}"
```

Local:
```bash
curl -X POST http://localhost:8000/api/eval/token -H "Content-Type: application/json" -d "{\"diet\":\"veg\",\"allergens\":[\"peanut\"],\"city\":\"Hyderabad\",\"budget\":500}"
```
Returns `{"token":"..."}` usable as MCP bearer token.

## MCP
Endpoint: `POST https://twiggy-genie-final.onrender.com/mcp` with `Authorization: Bearer <token>`

Tools: search_restaurants, get_menu, add_to_cart, view_cart, preview_order, place_order, track_order, cancel_order

Test with MCP Inspector pointing to deployed `/mcp` URL above. Opening `/mcp` in browser shows Method Not Allowed because MCP uses POST, not GET.

Verified with a real MCP client test against the deployed server: initialize OK, tools/list returned all 8 tools, tools/call search_restaurants OK.

## Features status
- M1 Auth/profile: done (signup/login, diet, allergens, city, budget, per-user cart/orders)
- M2 Commerce API: done (filters, ETA, lifecycle simulator, closed restaurant block, real dataset v1: 120 restaurants R001-R120 / 3000 dishes D0001-D3000 in data/)
- M3 MCP server: done (Streamable HTTP JSON-RPC, typed schemas, per-user auth, confirmation id)
- M4 Genie agent: done (multi-turn make it two, swap less spicy, clarifying question, preview + yes, track/cancel/reorder chat commands)
- M5 Guardrails in code: done (allergen, diet/Jain, closed, >2000 flag, injection ignored)
- M6 Evals: `python evals/run_evals.py` (40 intents from data/intents.json)
- Bonus: Voice input and voice reply, Hinglish keywords, group orders, weather suggestions

## Evals results
```
40/40 passed
Task success rate: 100.0%
Constraint violations: 0
Average tool calls per task: 3.27
Average latency: 38.2 ms
Cost per task: Rs 0 (rule-based agent, no paid LLM API calls)
```

## AI usage log
Built with AI assistance; all code reviewed and understood by author. Agent uses rule-based fallback so it works without API key; GROQ_API_KEY/GEMINI_API_KEY can be added in .env for LLM mode.

## Test login
Use signup on API or eval token above. Genie auto-creates demo veg/peanut-allergy user.

## Optional features completed
- G1 Streaming replies (SSE `/api/chat/stream`) with visible tool trace
- G2 Preference memory from past orders (`/api/me/preferences`, "your usual...")
- G3 Live order tracking push into chat (SSE `/api/orders/{id}/stream`)
- Bonus: voice input, voice reply with Sound On/Off, Hinglish words, group orders, time/weather suggestions, track/cancel/reorder chat commands