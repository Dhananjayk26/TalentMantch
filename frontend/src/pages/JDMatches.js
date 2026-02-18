import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "../api/axios";

function JDMatches() {
  const [jds, setJds] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchJDs = async () => {
      try {
        const res = await axios.get("/resumes/jd/");
        setJds(res.data);
      } catch (err) {
        alert("Failed to load Job Descriptions");
      }
    };

    fetchJDs();
  }, []);

  return (
    <div style={styles.container}>
      <h2>Job Descriptions</h2>

      {jds.length === 0 && <p>No Job Descriptions found.</p>}

      <div style={styles.grid}>
        {jds.map((jd) => (
          <div key={jd.id} style={styles.card}>
            <div>
              <h3 style={styles.title}>{jd.title}</h3>
              <p style={styles.id}>JD #{jd.id}</p>

              <p style={styles.desc}>
                {jd.raw_text.length > 250
                  ? jd.raw_text.slice(0, 250) + "..."
                  : jd.raw_text}
              </p>
            </div>

            <button
              style={styles.button}
              onClick={() => navigate(`/matches/${jd.id}`)}
            >
              View Matches
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}

const styles = {
  container: {
    padding: "20px",
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fill, minmax(300px, 1fr))",
    gap: "20px",
    marginTop: "20px",
  },
  card: {
    background: "#ffffff",
    borderRadius: "8px",
    padding: "16px",
    boxShadow: "0 4px 12px rgba(0,0,0,0.08)",
    display: "flex",
    flexDirection: "column",
    justifyContent: "space-between",
  },
  title: {
    margin: "0 0 4px 0",
    color: "#1e293b",
  },
  id: {
    fontSize: "12px",
    color: "#64748b",
    marginBottom: "10px",
  },
  desc: {
    fontSize: "14px",
    color: "#334155",
    marginBottom: "16px",
  },
  button: {
    alignSelf: "flex-start",
    background: "#2563eb",
    color: "white",
    border: "none",
    padding: "8px 12px",
    borderRadius: "4px",
    cursor: "pointer",
  },
};

export default JDMatches;
