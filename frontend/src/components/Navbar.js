import { Link, useNavigate } from "react-router-dom";

function Navbar() {
  const navigate = useNavigate();

  const logout = () => {
    localStorage.removeItem("token");
    navigate("/");
  };

  return (
    <nav style={styles.nav}>
      <h3 style={styles.logo}>TalentMatch</h3>

      <div style={styles.links}>
        <Link to="/create-jd" style={styles.link}>Create JD</Link>
        <Link to="/upload-resume" style={styles.link}>Upload Resume</Link>
        <Link to="/matches" style={styles.link}>JD Matches</Link>
        <button onClick={logout} style={styles.logout}>Logout</button>
      </div>
    </nav>
  );
}

const styles = {
  nav: {
    display: "flex",
    justifyContent: "space-between",
    padding: "12px 20px",
    background: "#1e293b",
    alignItems: "center",
  },
  logo: {
    margin: 0,
    color: "white",
  },
  links: {
    display: "flex",
    gap: "16px",
    alignItems: "center",
  },
  link: {
    color: "white",
    textDecoration: "none",
    fontWeight: "500",
  },
  logout: {
    background: "#ef4444",
    color: "white",
    border: "none",
    padding: "6px 10px",
    cursor: "pointer",
  },
};
export default Navbar;
