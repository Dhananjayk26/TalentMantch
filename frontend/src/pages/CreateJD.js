import { useState } from "react";
import api from "../api/axios";

export default function CreateJD() {
  const [title, setTitle] = useState("");
  const [rawText, setRawText] = useState("");
  const [message, setMessage] = useState("");

  const submitJD = async () => {
    try {
      await api.post("resumes/jd/create/", {
        title,
        raw_text: rawText,
      });

      setMessage("Job Description created successfully");
      setTitle("");
      setRawText("");
    } catch (err) {
      setMessage("Failed to create Job Description");
    }
  };

  return (
      <div style={{ padding: "20px" }}>
  <h2>Page Title</h2>


    <div className="page">
      <h2>Create Job Description</h2>

      <input
        placeholder="Job Title"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
      />

      <textarea
        rows="8"
        placeholder="Paste job description here"
        value={rawText}
        onChange={(e) => setRawText(e.target.value)}
      />

      <button onClick={submitJD}>Create JD</button>

      {message && <p>{message}</p>}
    </div>
          </div>
  );
}
