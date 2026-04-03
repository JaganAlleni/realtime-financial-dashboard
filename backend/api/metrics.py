from fastapi import APIRouter
from backend.services.feed import MarketFeedService

router = APIRouter()
feed = MarketFeedService()

@router.get("/snapshot")
async def get_snapshot():
    """Get current snapshot of all market metrics."""
    return await feed.get_latest_snapshot()

@router.get("/summary")
async def get_summary():
    """Get high-level market summary stats."""
    snapshot = await feed.get_latest_snapshot()
    tickers = snapshot["data"]
    gainers = sorted(tickers.values(), key=lambda x: x["change_pct"], reverse=True)[:3]
    losers = sorted(tickers.values(), key=lambda x: x["change_pct"])[:3]
    return {
        "total_tickers": len(tickers),
        "top_gainers": gainers,
        "top_losers": losers,
        "timestamp": snapshot["timestamp"]
    }
