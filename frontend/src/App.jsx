import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [inspection, setInspection] = useState(null);
  const [thermal, setThermal] = useState(null);
  const [report, setReport] = useState("");
  const [loading, setLoading] = useState(false);
  const [darkMode, setDarkMode] = useState(false);

  const handleSubmit = async () => {
    if (!inspection || !thermal) {
      alert("Please upload both PDF files.");
      return;
    }

    const formData = new FormData();

    formData.append("inspection", inspection);
    formData.append("thermal", thermal);

    setLoading(true);

    try {
      const response = await axios.post(
        "http://127.0.0.1:5050/upload",
        formData,
      );

      console.log(response.data);

      setReport(response.data.ddr_report);
    } catch (error) {
      console.log(error);
      alert("Upload Failed");
    }

    setLoading(false);
  };

  return (
    <div className={darkMode ? "container dark" : "container"}>
      <h1>🏠 AI DDR Report Generator</h1>

      <div className="theme-container">
        <button className="theme-btn" onClick={() => setDarkMode(!darkMode)}>
          {darkMode ? "☀ Light Mode" : "🌙 Dark Mode"}
        </button>
      </div>

      <p className="subtitle">AI-Powered Building Damage Analysis System</p>

      <div className="upload-box">
        <h3>📄 Inspection Report</h3>
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setInspection(e.target.files[0])}
        />
      </div>

      <div className="upload-box">
        <h3>🌡️ Thermal Report</h3>
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setThermal(e.target.files[0])}
        />
      </div>

      <button onClick={handleSubmit}>
        {loading ? "Generating..." : "Generate DDR"}
      </button>

      {report && (
        <div className="report">
          <h2>Generated DDR Report</h2>

          <pre>{report}</pre>

          <a
            href="http://127.0.0.1:5050/download"
            target="_blank"
            rel="noreferrer"
          >
            <button className="download-btn">Download PDF Report</button>
          </a>
        </div>
      )}
    </div>
  );
}

export default App;
