import type { SentimentTrend } from "@/types/sentiment";

const API_BASE = "/api/v1";

export async function fetchSentimentTrends(): Promise<SentimentTrend[]> {
  const response = await fetch(`${API_BASE}/sentiment/trends`);
  if (!response.ok) {
    throw new Error(`Failed to fetch trends: ${response.status}`);
  }
  // API stub returns { status: "not_implemented" } for now
  // Return empty array until backend is wired up
  return [];
}

export async function fetchAlerts(): Promise<unknown[]> {
  const response = await fetch(`${API_BASE}/alerts`);
  if (!response.ok) {
    throw new Error(`Failed to fetch alerts: ${response.status}`);
  }
  return [];
}
