
import { useEffect, useRef } from "react";
import * as d3 from "d3";
import "./FlameGraph.css";

function FlameGraph({ data }) {
  const chartRef = useRef(null);

  useEffect(() => {
    if (!data || !chartRef.current) return;

    const width = 900;
    const height = 260;

    const root = d3.hierarchy(data)
      .sum(node => node.children ? 0 : node.value);

    d3.partition()
      .size([width, height])(root);

    const svg = d3.select(chartRef.current);
    svg.selectAll("*").remove();

    const color = d3.scaleOrdinal(d3.schemeTableau10);

    const nodes = root.descendants().filter(node => node.depth > 0);

    const groups = svg
      .attr("viewBox", `0 0 ${width} ${height}`)
      .attr("width", width)
      .attr("height", height)
      .selectAll("g")
      .data(nodes)
      .join("g")
      .attr("transform", node =>
        `translate(${node.x0},${node.y0})`
      );

    groups.append("rect")
      .attr("width", node => Math.max(0, node.x1 - node.x0 - 2))
      .attr("height", node => Math.max(0, node.y1 - node.y0 - 2))
      .attr("fill", node => color(node.depth))
      .attr("rx", 3);

    groups.append("text")
      .attr("x", 5)
      .attr("y", 18)
      .attr("fill", "white")
      .attr("font-size", "12px")
      .text(node => node.data.name);

  }, [data]);

  return (
    <div className="flamegraph-container">
      <h2>Execution Flamegraph</h2>
      <p>Function execution hierarchy – sample data</p>
      <svg ref={chartRef}></svg>
    </div>
  );
}

export default FlameGraph;
