import { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

function App() {
  const [data, setData] = useState(null);
  const [segmentData, setSegmentData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // 🔹 Form state
  const [formData, setFormData] = useState({
    price: "",
    occupancy: "",
    segment: "Budget",
  });

  // 🔹 Fetch all analytics
  const fetchAnalytics = () => {
    setLoading(true);

    Promise.all([
      fetch("http://localhost:8000/summary").then((r) => r.json()),
      fetch("http://localhost:8000/revenue-by-segment").then((r) => r.json()),
    ])
      .then(([summary, segmentObj]) => {
        setData(summary);

        const segmentArray = Object.entries(segmentObj).map(
          ([segment, revenue]) => ({
            segment,
            revenue,
          })
        );

        setSegmentData(segmentArray);
        setError(null);
      })
      .catch((err) => {
        console.error(err);
        setError("Failed to fetch data");
      })
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    fetchAnalytics();
  }, []);

  // 🔹 Submit new listing
  const handleSubmit = (e) => {
    e.preventDefault();

    fetch("http://localhost:8000/add-listing", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        price: Number(formData.price),
        occupancy: Number(formData.occupancy),
        segment: formData.segment,
      }),
    })
      .then(() => {
        setFormData({ price: "", occupancy: "", segment: "Budget" });
        fetchAnalytics(); // 🔥 auto-refresh dashboard
      })
      .catch(console.error);
  };

  if (loading) return <h2>Loading...</h2>;
  if (error) return <h2>{error}</h2>;

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>Airbnb Analytics Dashboard</h1>

      {/* DASHBOARD CARDS */}
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(180px, 1fr))",
          gap: "20px",
          marginTop: "30px",
        }}
      >
        {[
          ["Avg Price", `₹${data.avg_price}`],
          ["Avg Occupancy", data.avg_occupancy],
          ["Avg Revenue", `₹${data.avg_revenue}`],
          ["Total Listings", data.total_listings],
        ].map(([label, value]) => (
          <div
            key={label}
            style={{
              padding: "20px",
              background: "#fff",
              borderRadius: "10px",
              boxShadow: "0 4px 10px rgba(0,0,0,0.08)",
              textAlign: "center",
            }}
          >
            <b>{label}</b>
            <br />
            {value}
          </div>
        ))}
      </div>

      {/* ADD LISTING FORM */}
      <h2 style={{ marginTop: "40px" }}>Add New Listing</h2>

      <form
        onSubmit={handleSubmit}
        style={{
          display: "flex",
          gap: "12px",
          marginBottom: "40px",
          flexWrap: "wrap",
        }}
      >
        <input
          type="number"
          placeholder="Price"
          value={formData.price}
          onChange={(e) =>
            setFormData({ ...formData, price: e.target.value })
          }
          required
        />

        <input
          type="number"
          step="0.01"
          placeholder="Occupancy (0–1)"
          value={formData.occupancy}
          onChange={(e) =>
            setFormData({ ...formData, occupancy: e.target.value })
          }
          required
        />

        <select
          value={formData.segment}
          onChange={(e) =>
            setFormData({ ...formData, segment: e.target.value })
          }
        >
          <option>Budget</option>
          <option>Mid</option>
          <option>Upper-Mid</option>
          <option>Premium</option>
          <option>Luxury</option>
        </select>

        <button type="submit">Add</button>
      </form>

      {/* REVENUE CHART */}
      <h2>Revenue by Segment</h2>

      <div style={{ width: "100%", height: 300 }}>
        <ResponsiveContainer>
          <BarChart data={segmentData}>
            <XAxis dataKey="segment" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="revenue" fill="#2563eb" />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

export default App;
