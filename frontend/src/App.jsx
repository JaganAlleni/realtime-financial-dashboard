import { useState, useEffect } from "react";
import Dashboard from "./components/Dashboard";
import TickerTable from "./components/TickerTable";
import PriceChart from "./components/PriceChart";
import useWebSocket from "./hooks/useWebSocket";
import "./App.css";

export default function App() {
  const [snapshot, setSnapshot] = useState({});
  const [selected, setSelected] = useState("AAPL");
  const [history, setHistory] = useState({});

  const { data, connected } = useWebSocket("ws://localhost:8000/ws/feed");

  useEffect(() => {
    if (!data?.data) return;
    setSnapshot(data.data);
    setHistory(prev => {
      const updated = { ...prev };
      Object.entries(data.data).forEach(([sym, tick]) => {
        if (!updated[sym]) updated[sym] = [];
        updated[sym] = [...updated[sym].slice(-29), { price: tick.price, time: tick.timestamp }];
      });
      return updated;
    });
  }, [data]);

  return (
    <div className="app">
      <header className="app-header">
        <h1>📈 Live Financial Dashboard</h1>
        <span className={`status ${connected ? "connected" : "disconnected"}`}>
          {connected ? "● Live" : "○ Connecting..."}
        </span>
      </header>
      <main className="app-main">
        <Dashboard snapshot={snapshot} />
        <div className="bottom-grid">
          <TickerTable
            snapshot={snapshot}
            selected={selected}
            onSelect={setSelected}
          />
          <PriceChart history={history[selected] || []} symbol={selected} />
        </div>
      </main>
    </div>
  );
}
