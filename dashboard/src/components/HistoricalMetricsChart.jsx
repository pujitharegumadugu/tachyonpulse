
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend
} from "recharts";

function HistoricalMetricsChart({ history }) {
  const chartData = history.map((item) => ({
    time: new Date(item.timestamp * 1000).toLocaleTimeString(),
    CPU: item.cpu_usage,
    Memory: item.memory_usage
  }));

  if (!chartData.length) {
    return <p>No historical data available for chart.</p>;
  }

  return (
    <div style={{ width: "100%", height: 350, padding: "20px" }}>
      <h2>CPU & Memory Usage History</h2>

      <ResponsiveContainer width="100%" height="85%">
        <LineChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="time" />
          <YAxis domain={[0, 100]} />
          <Tooltip />
          <Legend />

          <Line
            type="monotone"
            dataKey="CPU"
            stroke="#3b82f6"
            strokeWidth={2}
          />

          <Line
            type="monotone"
            dataKey="Memory"
            stroke="#22c55e"
            strokeWidth={2}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

export default HistoricalMetricsChart;
