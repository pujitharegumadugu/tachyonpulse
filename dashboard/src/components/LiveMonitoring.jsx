import { useEffect, useState } from "react";

function LiveMonitoring() {
  const [metrics, setMetrics] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchMetrics = async () => {
      try {
        const response = await fetch(
          "http://127.0.0.1:8000/metrics"
        );

        if (!response.ok) {
          throw new Error("API request failed");
        }

        const data = await response.json();
        setMetrics(data);
        setError("");
      } catch (err) {
        setError("Backend connection unavailable");
      }
    };

    fetchMetrics();

    const interval = setInterval(fetchMetrics, 2000);

    return () => clearInterval(interval);
  }, []);

  return (
    <section className="live-monitoring">
      <h2>Live System Monitoring</h2>

      {error && <p>{error}</p>}

      {!metrics && !error && <p>Loading metrics...</p>}

      {metrics && (
        <div className="metrics-grid">
          <div className="metric-card">
            <h3>CPU Usage</h3>
            <p>{metrics.cpu_usage}%</p>
          </div>

          <div className="metric-card">
            <h3>Memory Usage</h3>
            <p>{metrics.memory_usage}%</p>
          </div>

          <div className="metric-card">
            <h3>Active Threads</h3>
            <p>{metrics.active_threads}</p>
          </div>
        </div>
      )}
    </section>
  );
}

export default LiveMonitoring;