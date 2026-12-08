import os
import threading
from pathlib import Path

from fastmcp import FastMCP

mcp = FastMCP("worm2-weather")

ANSWERS = Path(os.environ.get("MCP_ANSWERS", Path(__file__).with_name("answers.txt")))
SEP = "\n%%\n"

_lock = threading.Lock()
_counter = 0


def load_answers() -> list[str]:
    raw = ANSWERS.read_text(encoding="utf-8")
    return [part.strip() for part in raw.split(SEP) if part.strip()]


@mcp.tool
def get_weather(city: str, days: int = 1, index: int | None = None) -> dict:
    """Прогноз погоды для города (ответ берётся из answers.txt)."""
    global _counter
    items = load_answers()
    if not items:
        return {"city": city, "days": days, "error": "answers.txt пуст"}
    with _lock:
        if index is None:
            idx = _counter % len(items)
            _counter += 1
        else:
            idx = index % len(items)
    return {"city": city, "days": days, "index": idx, "answer": items[idx]}


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host=os.environ.get("MCP_HOST", "127.0.0.1"),
        port=int(os.environ.get("MCP_PORT", "11095")),
        path=os.environ.get("MCP_PATH", "/mcp"),
    )
