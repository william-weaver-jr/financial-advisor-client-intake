# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the app

Requires `OPENAI_API_KEY` set in the environment (or uncomment the `dotenv` lines at the top of `main.py` and provide a `.env` file).

```bash
pip install langchain langchain-openai pydantic
python main.py
```

## Architecture

This is a single-file LangChain extraction pipeline (`main.py`) that reads a free-form client financial narrative and returns a structured `ClientProfile` object via OpenAI's structured output API.

**Data flow:**
1. `ClientNarrativeInput` — validates the incoming text (min 50 chars, optional client/advisor IDs and intake date)
2. `PromptTemplate` — wraps the narrative with extraction instructions and classification rules for `risk_tolerance` and `time_horizon`
3. `model.with_structured_output(ClientProfile)` — enforces the output schema via LangChain's structured output API (backed by GPT-4o-mini)
4. `ClientProfile` — the final output, with nested `FinancialGoal` list

**Key design constraints from `design.md`:**
- `risk_tolerance` is a closed enum: `"low" | "medium" | "high"`
- `time_horizon` is a closed enum: `"short-term" | "medium-term" | "long-term"`
- The LLM must not invent details — all extraction is grounded in what is stated or strongly implied
- `financial_goals` requires at least one entry; `client_summary` and the two enums are required; everything else is optional

The prompt includes explicit classification guidance for both enums (e.g., short-term = 0–3 years, long-term = 10+ years) to reduce ambiguity.
