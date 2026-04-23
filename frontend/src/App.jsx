import { useState } from "react";

import { getPerformance, uploadCsv } from "./api";
import CsvUpload from "./components/CsvUpload";
import PerformanceChart from "./components/PerformanceChart";

export default function App() {
  const [totalProfit, setTotalProfit] = useState(null);
  const [performanceData, setPerformanceData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleUpload = async ({ file, userEmail, userName }) => {
    setLoading(true);
    setError("");
    try {
      const uploadResult = await uploadCsv({ file, userEmail, userName });
      setTotalProfit(uploadResult.total_profit);

      const performance = await getPerformance(userEmail);
      setPerformanceData(Array.isArray(performance.data) ? performance.data : []);
    } catch (err) {
      setError(err.message || "Unexpected error.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="container">
      <h1>Trade Analyzer Dashboard</h1>
      <CsvUpload onUpload={handleUpload} loading={loading} />
      {error && <p className="error">{error}</p>}
      {totalProfit !== null && <p className="profit">Total Profit/Loss: {totalProfit.toFixed(2)}</p>}
      <PerformanceChart data={performanceData} />
    </main>
  );
}
