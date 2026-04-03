import { useState, useEffect, useRef } from "react";

export default function useWebSocket(url) {
  const [data, setData] = useState(null);
  const [connected, setConnected] = useState(false);
  const ws = useRef(null);

  useEffect(() => {
    function connect() {
      ws.current = new WebSocket(url);
      ws.current.onopen = () => setConnected(true);
      ws.current.onclose = () => {
        setConnected(false);
        setTimeout(connect, 2000); // auto-reconnect
      };
      ws.current.onerror = () => ws.current.close();
      ws.current.onmessage = (e) => {
        try { setData(JSON.parse(e.data)); } catch {}
      };
    }
    connect();
    return () => ws.current?.close();
  }, [url]);

  return { data, connected };
}
