import {
  CartesianGrid,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis
} from "recharts";

export default function PerformanceChart({ data }) {
  if (!data || data.length === 0) {
    return (
      <div className="card">
        <h2>Performance</h2>
        <p>No data available yet.</p>
      </div>
    );
  }

  return (
    <div className="card">
      <h2>Performance Over Time</h2>
      <div className="chart">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="date" />
            <YAxis />
            <Tooltip />
            <Line type="monotone" dataKey="profit_loss" stroke="#2563eb" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
