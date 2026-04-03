from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from backend.api import metrics, ticker
from backend.services.connection_manager import ConnectionManager
from backend.services.feed import MarketFeedService
import asyncio

app = FastAPI(
    title="Real-Time Financial Dashboard API",
    description="Live financial metrics streamed via WebSockets, backed by Redis",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

manager = ConnectionManager()
feed = MarketFeedService()

app.include_router(metrics.router, prefix="/api/v1/metrics", tags=["metrics"])
app.include_router(ticker.router, prefix="/api/v1/tickers", tags=["tickers"])

@app.websocket("/ws/feed")
async def websocket_feed(websocket: WebSocket):
    """
    WebSocket endpoint — streams live market metrics to connected clients.
    Each client receives updates every second.
    """
    await manager.connect(websocket)
    try:
        while True:
            data = await feed.get_latest_snapshot()
            await manager.broadcast(data)
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.websocket("/ws/ticker/{symbol}")
async def websocket_ticker(websocket: WebSocket, symbol: str):
    """Stream live updates for a specific ticker symbol."""
    await manager.connect(websocket)
    try:
        while True:
            data = await feed.get_ticker(symbol.upper())
            await websocket.send_json(data)
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
