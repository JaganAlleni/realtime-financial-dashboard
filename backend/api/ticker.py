from fastapi import APIRouter, HTTPException
from backend.services.feed import MarketFeedService, TICKERS

router = APIRouter()
feed = MarketFeedService()

@router.get("/")
async def list_tickers():
    """List all available ticker symbols."""
    return {"tickers": TICKERS}

@router.get("/{symbol}")
async def get_ticker(symbol: str):
    """Get latest data for a specific ticker."""
    if symbol.upper() not in TICKERS:
        raise HTTPException(status_code=404, detail=f"Ticker {symbol} not found")
    return await feed.get_ticker(symbol.upper())
