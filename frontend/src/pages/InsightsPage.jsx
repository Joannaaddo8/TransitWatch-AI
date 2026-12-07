import { useEffect, useState } from "react";
import API from "../services/api";
import InsightsCard from "../components/InsightsCard";

function cleanText(text) {
  if (!text) return "";

  return text
    .replaceAll("**", "")
    .replaceAll("###", "")
    .replaceAll("\\n", "\n");
}

function InsightsPage({ insights }) {
  const [opsSummary, setOpsSummary] = useState(null);

  useEffect(() => {
    API.get("/summary")
      .then((res) => setOpsSummary(res.data.data))
      .catch((err) => console.error(err));
  }, []);

  return (
    <>
      <h2>🤖 AI Insights</h2>

      {opsSummary && (
        <div
          style={{
            background: "#132238",
            padding: "25px",
            borderRadius: "12px",
            marginBottom: "25px",
            color: "white",
            border: "1px solid #2f4f75",
          }}
        >
          <h3>🧠 Operational Summary</h3>

          <p>
            <b>Method:</b> {opsSummary.method}
          </p>

          <hr />

          <h3>Transit Operations Summary</h3>

          <h4>Current Performance</h4>

          <p>
            <b>Reliability:</b> {opsSummary.metrics.reliability_score}%
          </p>

          <p>
            <b>Delay Frequency:</b>{" "}
            {opsSummary.metrics.delay_frequency_percent}%
          </p>

          <p>
            <b>Peak Hour:</b>{" "}
            {opsSummary.metrics.peak_disruption_hour}
          </p>

          <hr />

          <h4>Key Findings</h4>

          <ul style={{ textAlign: "left", display: "inline-block" }}>
            {opsSummary.metrics.worst_routes.map((route, index) => (
              <li key={route}>
                {route} is ranked #{index + 1} lowest for reliability.
              </li>
            ))}
            <li>
              Peak congestion occurs around{" "}
              {opsSummary.metrics.peak_disruption_hour}.
            </li>
          </ul>

          <hr />

          <h4>Recommendations</h4>

          <ul style={{ textAlign: "left", display: "inline-block" }}>
            <li>Increase service frequency during peak periods.</li>
            <li>Implement traffic signal priority where possible.</li>
            {opsSummary.metrics.worst_routes.length > 0 && (
              <li>
                Monitor {opsSummary.metrics.worst_routes[0]} for operational
                improvements.
              </li>
            )}
          </ul>

          <hr />

          <h4>Summary</h4>

<p
  style={{
    whiteSpace: "pre-line",
    lineHeight: "1.8",
    textAlign: "left",
    padding: "0 20px",
  }}
>
  {cleanText(opsSummary.summary)}
</p>
        </div>
      )}

      <h3>📊 Rule-Based Operational Insights</h3>

      {insights.map((item, index) => (
        <InsightsCard key={index} item={item} />
      ))}
    </>
  );
}

export default InsightsPage;