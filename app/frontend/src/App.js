import React, { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [password, setPassword] = useState("");
  const [status, setStatus] = useState("");

  // Handle file selection
  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  // Encrypt / Decrypt handler
  const handleAction = async (type) => {
    if (!file || !password) {
      setStatus("⚠️ Please select a file and enter password");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);
    formData.append("password", password);

    try {
      setStatus("⏳ Processing...");

      const response = await fetch(`http://localhost:8000/${type}/`, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error("Server error");
      }

      // ✅ FIX: Handle file response
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);

      const a = document.createElement("a");
      a.href = url;

      // Dynamic filename
      if (type === "encrypt") {
        a.download = file.name + ".enc";
      } else {
        a.download = "decrypted_" + file.name;
      }

      document.body.appendChild(a);
      a.click();
      a.remove();

      setStatus("✅ Success! File downloaded");
    } catch (error) {
      console.error(error);
      setStatus("❌ Error occurred");
    }
  };

  return (
    <div className="app-container">
      <div className="card">
        <h1>🔐 Secure File Locker</h1>
        <p className="subtitle">AES-256 Encryption Tool</p>

        {/* File Upload */}
        <div className="upload-box">
          <input type="file" onChange={handleFileChange} />
          {file && <p className="file-name">{file.name}</p>}
        </div>

        {/* Password */}
        <input
          type="password"
          placeholder="Enter Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          className="password-input"
        />

        {/* Buttons */}
        <div className="buttons">
          <button onClick={() => handleAction("encrypt")}>
            Encrypt 🔒
          </button>
          <button onClick={() => handleAction("decrypt")}>
            Decrypt 🔓
          </button>
        </div>

        {/* Status */}
        <p className="status">{status}</p>
      </div>
    </div>
  );
}

export default App;