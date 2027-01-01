import asyncio
import json
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
from mcp import Client

from src.server import mcp

ROOT = Path(__file__).resolve().parent.parent
MODEL = "gemini-3.5-flash-lite"

load_dotenv(ROOT / ".env")


async def get_tools():
    async with Client(mcp) as client:
        return (await client.list_tools()).tools


def main():
    declarations = [
        types.FunctionDeclaration(name=t.name, description=t.description,
                                  parameters_json_schema=t.input_schema)
        for t in asyncio.run(get_tools())
    ]
    config = types.GenerateContentConfig(
        tools=[types.Tool(function_declarations=declarations)])
    gemini = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    cases = json.loads((ROOT / "evals" / "tool_cases.json").read_text(encoding="utf-8"))
    passed = 0

    for case in cases:
        response = gemini.models.generate_content(
            model=MODEL, contents=case["q"], config=config)
        call = response.function_calls[0] if response.function_calls else None
        got = call.name if call else None

        ok = got == case["tool"]
        if ok and "confirm" in case:
            ok = call.args.get("confirm", False) == case["confirm"]
        passed += ok

        print(f"{'PASS' if ok else 'FAIL'} | {case['q']} | expected={case['tool']} "
              f"got={got} args={dict(call.args) if call else {}}")
        time.sleep(13)  # free tier rate limit

    print(f"\nScore: {passed}/{len(cases)}")


main()