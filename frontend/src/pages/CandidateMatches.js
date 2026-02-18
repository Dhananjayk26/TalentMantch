import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import axios from "../api/axios";

function CandidateMatches() {
  const { jd_id } = useParams();
  const navigate = useNavigate();

  const [candidates, setCandidates] = useState([]);
  const [jdTitle, setJdTitle] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchMatches = async () => {
      try {
        const res = await axios.get(
          `/resumes/jd/${jd_id}/matches/`
        );

        setCandidates(res.data.results || []);
        setJdTitle(res.data.jd_title || "");
      } catch (err) {
        alert("Failed to load candidate matches");
      } finally {
        setLoading(false);
      }
    };

    fetchMatches();
  }, [jd_id]);

  if (loading) {
    return <p style={{ padding: 20 }}>Loading matches...</p>;
  }

  return (
    <div style={styles.container}>
      <button onClick={() => navigate(-1)} style={styles.back}>
        ← Back to JDs
      </button>

      <h2>Matches for: {jdTitle}</h2>

      {candidates.length === 0 && (
        <p>No matching candidates found.</p>
      )}

      {candidates.map((c, index) => (
        <div key={index} style={styles.rowCard}>
          {/* LEFT */}
          <div style={styles.left}>
            <h3 style={styles.name}>
              {c.name || "Unnamed Candidate"}
            </h3>
            <p style={styles.meta}>
              Candidate ID: {c.candidate_id}
            </p>
            {c.email && (
              <p style={styles.meta}>{c.email}</p>
            )}
          </div>

          {/* MIDDLE */}
          <div style={styles.middle}>
            <p>
              <strong>Score:</strong>{" "}
              {c.final_score?.toFixed(1)}%
            </p>
            <p>
              <strong>Fit:</strong>{" "}
              <span style={fitStyle(c.fit)}>
                {c.fit.toUpperCase()}
              </span>
            </p>
          </div>

          {/* RIGHT */}
          <div style={styles.right}>
            <p>
              <strong>Matched:</strong>{" "}
              {(c.matched_required || []).length > 0
                ? c.matched_required.join(", ")
                : "—"}
            </p>

            <p>
              <strong>Contact:</strong>{" "}
              {c.phone || "Not available"}
            </p>
          </div>
        </div>
      ))}
    </div>
  );
}

const fitStyle = (fit) => {
  const colors = {
    excellent: "#16a34a",
    good: "#2563eb",
    potential: "#d97706",
    low: "#dc2626",
  };
  return {
    color: colors[fit] || "#334155",
    fontWeight: "600",
  };
};

const styles = {
  container: {
    padding: "20px",
  },
  back: {
    marginBottom: "10px",
    background: "transparent",
    border: "none",
    color: "#2563eb",
    cursor: "pointer",
    fontSize: "14px",
  },
  rowCard: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    background: "#ffffff",
    padding: "14px 16px",
    borderRadius: "8px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.08)",
    marginBottom: "12px",
  },
  left: {
    flex: 2,
  },
  middle: {
    flex: 1,
  },
  right: {
    flex: 3,
    fontSize: "14px",
    color: "#334155",
  },
  name: {
    margin: 0,
    color: "#1e293b",
  },
  meta: {
    fontSize: "12px",
    color: "#64748b",
  },
};

export default CandidateMatches;
