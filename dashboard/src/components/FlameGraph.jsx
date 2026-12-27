import "./FlameGraph.css";
import { useEffect, useRef } from "react";
import * as d3 from "d3";
import { flamegraph } from "d3-flame-graph";
import "d3-flame-graph/dist/d3-flamegraph.css";

function FlameGraph({ data }) {
  const chartRef = useRef(null);

  useEffect(() => {
    if (!chartRef.current || !data) return;

    chartRef.current.innerHTML = "";

    const chart = flamegraph()
      .width(900)
      .cellHeight(24)
      .transitionDuration(500)
      .minFrameSize(2);

    d3.select(chartRef.current)
      .datum(data)
      .call(chart);

  }, [data]);

  return (
    <div className="flamegraph-container">
      <h2>Execution Flamegraph</h2>
      <p>Sample function execution profile</p>
      <div ref={chartRef} />
    </div>
  );
}

export default FlameGraph;
