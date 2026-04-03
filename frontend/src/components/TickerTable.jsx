export default function TickerTable({ snapshot, selected, onSelect }) {
  const rows = Object.values(snapshot).sort((a, b) => a.symbol.localeCompare(b.symbol));

  return (
    <div className="ticker-table-wrap">
      <h2>Market Tickers</h2>
      <table className="ticker-table">
        <thead>
          <tr>
            <th>Symbol</th><th>Price</th><th>Change</th><th>Change %</th><th>Volume</th>
          </tr>
        </thead>
        <tbody>
          {rows.map(t => (
            <tr
              key={t.symbol}
              className={`${selected === t.symbol ? "selected" : ""} ${t.change_pct >= 0 ? "up" : "down"}`}
              onClick={() => onSelect(t.symbol)}
            >
              <td><strong>{t.symbol}</strong></td>
              <td>${t.price.toFixed(2)}</td>
              <td>{t.change >= 0 ? "+" : ""}{t.change.toFixed(2)}</td>
              <td>{t.change_pct >= 0 ? "+" : ""}{t.change_pct.toFixed(2)}%</td>
              <td>{t.volume?.toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
