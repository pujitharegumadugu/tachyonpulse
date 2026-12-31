import HistoricalMetricsChart from "./HistoricalMetricsChart";
import { useEffect, useState } from "react";

function HistoricalMetrics() {
  const [history, setHistory] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/historical-metrics")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Unable to load historical metrics");
        }
        return response.json();
      })
      .then((data) => {
        setHistory(Array.isArray(data) ? data : []);
      })
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h2>Historical Performance Monitoring</h2>
      
      <HistoricalMetricsChart history={history} />

      {error && <p>{error}</p>}

      {!error && history.length === 0 && (
        <p>No historical data available.</p>
      )}

      {history.length > 0 && (
        <table style={{
          width: "100%",
          borderCollapse: "collapse",
          textAlign: "left"
        }}>
          <thead>
            <tr>
              <th>Timestamp</th>
              <th>CPU Usage</th>
              <th>Memory Usage</th>
            </tr>
          </thead>

          <tbody>
            {history.map((item, index) => (
              <tr key={index}>
                <td>
                  {new Date(item.timestamp * 1000).toLocaleString()}
                </td>
                <td>{item.cpu_usage}%</td>
                <td>{item.memory_usage}%</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default HistoricalMetrics;
