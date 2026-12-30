
import { useEffect, useState } from "react";

function FunctionProfile() {
  const [profile, setProfile] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/function-profile")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to load function profile");
        }
        return response.json();
      })
      .then((data) => setProfile(data))
      .catch((err) => setError(err.message));
  }, []);

  if (error) return <p>{error}</p>;
  if (!profile) return <p>Loading function profile...</p>;

  const comparisons = profile.function_comparison || {};

  return (
    <div style={{ padding: "20px" }}>
      <h2>Function Profiling Results</h2>

      <table style={{
        width: "100%",
        borderCollapse: "collapse",
        textAlign: "left"
      }}>
        <thead>
          <tr>
            <th>Function</th>
            <th>Before (ms)</th>
            <th>After (ms)</th>
            <th>Difference (ms)</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>
          {Object.entries(comparisons).map(([name, result]) => (
            <tr key={name}>
              <td>{name}</td>
              <td>{result.before_ms}</td>
              <td>{result.after_ms}</td>
              <td>{result.difference_ms}</td>
              <td>{result.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default FunctionProfile;

