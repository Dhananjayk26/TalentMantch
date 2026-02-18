import { useState } from "react";
import api from "../api/axios";

export default function UploadResume() {
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState("");

  const uploadResume = async () => {
    if (!file) {
      setMessage("Please select a resume file");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      await api.post("resumes/upload/", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setMessage("Resume uploaded successfully");
      setFile(null);
    } catch (err) {
      setMessage("Failed to upload resume");
    }
  };

  return (
      <div style={{ padding: "20px" }}>
  <h2>Page Title</h2>
    <div className="page" style={{ maxWidth: "500px" }}>
      <h2>Upload Resume</h2>

      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={uploadResume}>Upload</button>

      {message && <p>{message}</p>}
    </div>
        </div>
  );
}
