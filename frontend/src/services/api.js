const API_BASE = "http://localhost:8000"; 

export async function getReviews() {
  const res = await fetch(`${API_BASE}/api/reviews`);
  return res.json();
}
