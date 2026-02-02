const BASE_URL = "http://127.0.0.1:8000";

export async function getSummary() {
  const res = await fetch(`${BASE_URL}/summary`);
  return res.json();
}

export async function getRevenueBySegment() {
  const res = await fetch(`${BASE_URL}/revenue-by-segment`);
  return res.json();
}

export async function getBestSegment() {
  const res = await fetch(`${BASE_URL}/best-segment`);
  return res.json();
}
