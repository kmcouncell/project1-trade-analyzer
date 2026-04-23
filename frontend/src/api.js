const API_BASE_URL = "http://127.0.0.1:8000";

export async function uploadCsv({ file, userEmail, userName }) {
  const formData = new FormData();
  formData.append("file", file);
  formData.append("user_email", userEmail);
  formData.append("user_name", userName);

  const response = await fetch(`${API_BASE_URL}/upload`, {
    method: "POST",
    body: formData
  });

  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.detail || "Upload failed.");
  }

  return response.json();
}

export async function getPerformance(userEmail) {
  const response = await fetch(`${API_BASE_URL}/analyze/performance?user_email=${encodeURIComponent(userEmail)}`);
  if (!response.ok) {
    throw new Error("Failed to fetch performance data.");
  }
  return response.json();
}
