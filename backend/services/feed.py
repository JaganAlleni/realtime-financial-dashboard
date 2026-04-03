import redis.asyncio as redis
import json
import random
import os
from datetime import datetime

TICKERS = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "META", "NVDA", "JPM"]

class MarketFeedService:
    """
    Simulates a live market data feed.
    In production, replace simulate_tick() with a real market data API.
    All data is cached in Redis for fast retrieval.
    """

    def __init__(self):
        self.redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
        self._redis = None

    async def _get_redis(self):
        if not self._redis:
            self._redis = await redis.from_url(self.redis_url, decode_responses=True)
        return self._redis

    def _simulate_tick(self, symbol: str, base_price: float) -> dict:
        """Simulate a realistic price tick with random walk."""
        change_pct = random.uniform(-0.02, 0.02)
        price = round(base_price * (1 + change_pct), 2)
        change = round(price - base_price, 2)
        return {
            "symbol": symbol,
            "price": price,
            "change": change,
            "change_pct": round(change_pct * 100, 2),
            "volume": random.randint(10000, 500000),
            "timestamp": datetime.utcnow().isoformat()
        }

    async def get_ticker(self, symbol: str) -> dict:
        r = await self._get_redis()
        cached = await r.get(f"ticker:{symbol}")
        if cached:
            base = json.loads(cached)["price"]
        else:
            base = random.uniform(100, 1000)
        tick = self._simulate_tick(symbol, base)
        await r.setex(f"ticker:{symbol}", 5, json.dumps(tick))
        return tick

    async def get_latest_snapshot(self) -> dict:
        """Returns a full snapshot of all tracked tickers."""
        snapshot = {}
        for symbol in TICKERS:
            snapshot[symbol] = await self.get_ticker(symbol)
        return {
            "type": "snapshot",
            "data": snapshot,
            "timestamp": datetime.utcnow().isoformat()
        }
