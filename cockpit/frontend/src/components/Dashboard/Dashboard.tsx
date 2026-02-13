import { useEffect, useState } from "react";
import { fetchSentimentTrends } from "@/services/api";
import type { SentimentTrend } from "@/types/sentiment";

function Dashboard() {
  const [trends, setTrends] = useState<SentimentTrend[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchSentimentTrends()
      .then(setTrends)
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <p>Loading dashboard...</p>;
  }

  return (
    <section>
      <h2>Sentiment Overview</h2>
      {trends.length === 0 ? (
        <p>No sentiment data available yet. Connect a data source to begin.</p>
      ) : (
        <p>Rendering {trends.length} data points (chart integration pending).</p>
      )}
    </section>
  );
}

export default Dashboard;
