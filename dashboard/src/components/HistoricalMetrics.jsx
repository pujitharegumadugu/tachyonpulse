import { useEffect, useState } from "react";
import HistoricalMetricsChart from "./HistoricalMetricsChart";

function HistoricalMetrics() {
    const [history, setHistory] = useState([]);

    useEffect(() => {
        const fetchHistory = async () => {
            try {
                const response = await fetch(
                    "http://127.0.0.1:8000/historical-metrics"
                );

                const data = await response.json();
                setHistory(data);
            } catch (error) {
                console.error("Error fetching historical metrics:", error);
            }
        };

        fetchHistory();

        const interval = setInterval(fetchHistory, 5000);

        return () => clearInterval(interval);
    }, []);

    return (
        <div>
            <h2>Historical Performance Monitoring</h2>

            <HistoricalMetricsChart history={history} />

            <table>
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>CPU Usage (%)</th>
                        <th>Memory Usage (%)</th>
                    </tr>
                </thead>

                <tbody>
                    {history.map((record, index) => (
                        <tr key={index}>
                            <td>
                                {new Date(
                                    record.timestamp * 1000
                                ).toLocaleString()}
                            </td>
                            <td>{record.cpu_usage}</td>
                            <td>{record.memory_usage}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
}

export default HistoricalMetrics;