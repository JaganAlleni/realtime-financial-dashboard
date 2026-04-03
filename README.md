# Real-Time Financial Dashboard

A live financial data dashboard streaming market metrics via WebSockets, with a React frontend and Redis-backed Python API.

## Tech Stack
- **Python** + **FastAPI** — async WebSocket API
- **Redis** — fast ticker data caching
- **React** + **Recharts** — live charts and ticker table
- **Docker** + **Docker Compose** — one-command deployment

## Features
- Live market ticker streaming via WebSockets (updates every second)
- Subscribe to individual ticker symbols or full market snapshot
- Interactive price chart with 30-second rolling history
- Gainers/losers summary cards
- Auto-reconnecting WebSocket client
- Fully responsive dark-mode UI

## Quick Start

**Backend:**
```bash
docker-compose up --build
# API at http://localhost:8000
# Docs at http://localhost:8000/docs
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
# UI at http://localhost:5173
```

## WebSocket Endpoints

| Endpoint | Description |
|----------|-------------|
| `ws://localhost:8000/ws/feed` | Full market snapshot stream |
| `ws://localhost:8000/ws/ticker/{SYMBOL}` | Single ticker stream |

## REST Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/metrics/snapshot` | Current market snapshot |
| GET | `/api/v1/metrics/summary` | Gainers/losers summary |
| GET | `/api/v1/tickers/` | List all tickers |
| GET | `/api/v1/tickers/{symbol}` | Get specific ticker |

## Project Structure
```
realtime-financial-dashboard/
├── backend/
│   ├── main.py           # FastAPI app + WebSocket endpoints
│   ├── api/              # REST route handlers
│   └── services/         # Feed simulator, connection manager
├── frontend/
│   └── src/
│       ├── components/   # Dashboard, TickerTable, PriceChart
│       └── hooks/        # useWebSocket
├── docker-compose.yml
└── requirements.txt
```
