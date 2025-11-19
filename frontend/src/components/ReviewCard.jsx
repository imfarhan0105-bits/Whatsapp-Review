function formatDate(dateString) {
  const options = {
    day: "2-digit",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  };
  return new Date(dateString)
    .toLocaleString("en-GB", options)
    .replace(",", " ·");
}

export default function ReviewCard({ review }) {
  return (
    <div className="review-card" style={cardStyle}>
      <h3 style={nameStyle}>{review.user_name}</h3>

      <p><strong>Product:</strong> {review.product_name}</p>
      <p><strong>Review:</strong> {review.product_review}</p>

      <div style={footerStyle}>
        <span><strong>Number:</strong> {review.contact_number}</span>
        <span><strong>Time:</strong> {formatDate(review.created_at)}</span>
      </div>
    </div>
  );
}


const cardStyle = {
  background: "white",
  padding: "1.3rem",
  borderRadius: "10px",
  boxShadow: "0 3px 10px rgba(0,0,0,0.08)",
  border: "1px solid #eee",
};

const nameStyle = {
  marginTop: 0,
  marginBottom: "8px",
  color: "#1f2937",
};

const footerStyle = {
  marginTop: "15px",
  fontSize: "0.85rem",
  color: "#555",
  display: "flex",
  flexDirection: "column",
  gap: "4px",
};
