export interface SentimentTrend {
  timestamp: string;
  score: number;
  volume: number;
  source: string;
}

export interface Alert {
  id: string;
  severity: "low" | "medium" | "high" | "critical";
  title: string;
  description: string;
  source: string;
  created_at: string;
  acknowledged: boolean;
}
