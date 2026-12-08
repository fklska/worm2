import os

from fastmcp import FastMCP

mcp = FastMCP("worm2-weather")

STUB = "заглушка: реальный источник погоды не подключён"


@mcp.tool
def get_weather(city: str, days: int = 1) -> dict:
    """Прогноз погоды для города на несколько дней (пока заглушка)."""
    return {
        "city": city,
        "days": days,
        "note": STUB,
        "forecast": [
            {"date": "1970-01-01", "temp_min_c": 0, "temp_max_c": 0, "summary": "нет данных"}
            for _ in range(max(1, min(int(days), 14)))
        ],
    }


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host=os.environ.get("MCP_HOST", "127.0.0.1"),
        port=int(os.environ.get("MCP_PORT", "11095")),
        path=os.environ.get("MCP_PATH", "/mcp"),
    )
