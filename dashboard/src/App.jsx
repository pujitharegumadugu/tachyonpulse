import HistoricalMetrics from "./components/HistoricalMetrics";
import FunctionProfile from "./components/FunctionProfile";
import LiveMonitoring from "./components/LiveMonitoring";
import "./App.css";
import FlameGraph from "./components/FlameGraph";
import sampleProfile from "./data/sampleProfile";

function App() {
  return (
    <div className="dashboard">
      <header className="header">
        <h1>TachyonPulse</h1>
        <p>Production Async & Thread Profiler</p>
      </header>

      <section className="status">
        <h2>System Monitoring Dashboard</h2>
        <p className="active">● Monitoring Interface Active</p>
      </section>

      <div className="cards">
        <div className="card">
          <h3>CPU Usage</h3>
          <p>-- %</p>
        </div>

        <div className="card">
          <h3>Memory Usage</h3>
          <p>-- %</p>
        </div>

        <div className="card">
          <h3>Active Threads</h3>
          <p>--</p>
        </div>

        <div className="card">
          <h3>Async Tasks</h3>
          <p>--</p>
        </div>
      </div>

      <LiveMonitoring />
      
      <FlameGraph data={sampleProfile} />

      <FunctionProfile />

      <HistoricalMetrics />

      <footer>
        TachyonPulse | Performance Monitoring System
      </footer>
    </div>
  );
}

export default App;
