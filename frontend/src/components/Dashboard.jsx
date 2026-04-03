export default function Dashboard({ snapshot }) {
  const tickers = Object.values(snapshot);
  const gainers = tickers.filter(t => t.change_pct > 0).length;
  const losers = tickers.filter(t => t.change_pct < 0).length;
  const avgChange = tickers.length
    ? (tickers.reduce((s, t) => s + t.change_pct, 0) / tickers.length).toFixed(2)
    : 0;

  return (
    <div className="dashboard-cards">
      <div className="card">
        <div className="card-label">Tracking</div>
        <div className="card-value">{tickers.length} Tickers</div>
      </div>
      <div className="card green">
        <div className="card-label">Gainers</div>
        <div className="card-value">{gainers}</div>
      </div>
      <div className="card red">
        <div className="card-label">Losers</div>
        <div className="card-value">{losers}</div>
      </div>
      <div className={`card ${avgChange >= 0 ? "green" : "red"}`}>
        <div className="card-label">Avg Change</div>
        <div className="card-value">{avgChange}%</div>
      </div>
    </div>
  );
}
