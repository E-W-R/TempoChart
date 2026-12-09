"""Confirm each provider key works with one tiny call.

Usage:  uv run python scripts/check_keys.py
Reads keys from .env (see .env.example). Costs a fraction of a cent.
"""

from __future__ import annotations

import os
import sys

from dotenv import load_dotenv

from tempochart.config import ROOT, load_config

load_dotenv(ROOT / ".env")
cfg = load_config()


def check_anthropic() -> str:
    import anthropic

    client = anthropic.Anthropic()
    r = client.messages.create(
        model=cfg["generator_model"],
        max_tokens=64,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": "Reply with the single word: ok"}],
    )
    return f"stop_reason={r.stop_reason} usage=({r.usage.input_tokens} in, {r.usage.output_tokens} out)"


def _eval_model(provider: str) -> str:
    return next(m["model"] for m in cfg["eval_models"].values() if m["provider"] == provider)


def check_openai() -> str:
    from openai import OpenAI

    client = OpenAI()
    r = client.responses.create(
        model=_eval_model("openai"), input="Reply with the single word: ok", max_output_tokens=16
    )
    return f"status={r.status} usage={r.usage.input_tokens} in, {r.usage.output_tokens} out"


def check_openrouter() -> str:
    from openai import OpenAI

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
    r = client.chat.completions.create(
        model=_eval_model("openrouter"),
        messages=[{"role": "user", "content": "Reply with the single word: ok"}],
        max_tokens=16,
    )
    return f"finish={r.choices[0].finish_reason} usage={r.usage.prompt_tokens} in, {r.usage.completion_tokens} out"


def main() -> int:
    checks = {
        "ANTHROPIC_API_KEY": check_anthropic,
        "OPENAI_API_KEY": check_openai,
        "OPENROUTER_API_KEY": check_openrouter,
    }
    failed = 0
    for key, fn in checks.items():
        if not os.environ.get(key):
            print(f"[skip] {key} not set")
            failed += 1
            continue
        try:
            print(f"[ok]   {key}: {fn()}")
        except Exception as e:  # noqa: BLE001 - report any provider failure
            print(f"[FAIL] {key}: {type(e).__name__}: {e}")
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
