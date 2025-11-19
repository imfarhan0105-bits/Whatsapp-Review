import { useEffect, useState } from "react";
import { getReviews } from "../services/api";
import ReviewCard from "../components/ReviewCard";
import SearchBar from "../components/SearchBar";

export default function Reviews() {
  const [reviews, setReviews] = useState([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    async function fetchData() {
      const data = await getReviews();
      setReviews(data);
    }
    fetchData();
  }, []);

  const filtered = reviews.filter((r) =>
    (r.user_name + r.product_name)
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="reviews-page">
      <h2>All Reviews</h2>
      <SearchBar search={search} setSearch={setSearch} />

      <div className="reviews-list">
        {filtered.length > 0 ? (
          filtered.map((review) => (
            <ReviewCard key={review.id} review={review} />
          ))
        ) : (
          <p>No matching reviews.</p>
        )}
      </div>
    </div>
  );
}
