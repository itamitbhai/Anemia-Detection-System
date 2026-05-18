import { useState } from "react";
import "./App.css";

function App() {

  const [formData, setFormData] = useState({
    Gender: "Male",
    Hemoglobin: "",
    MCH: "",
    MCHC: "",
    MCV: ""
  });

  const [result, setResult] = useState(null);

  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {

    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {

    e.preventDefault();

    setLoading(true);

    try {

      const response = await fetch("http://127.0.0.1:5000/predict", {

        method: "POST",

        headers: {
          "Content-Type": "application/json"
        },

        body: JSON.stringify(formData)
      });

      const data = await response.json();

      setResult(data);

    } catch (error) {

      console.log(error);

      alert("Error connecting to backend");
    }

    setLoading(false);
  };

  return (

    <div className="container">

      <div className="card">

        <h1>Anemia Detection System</h1>

        <form onSubmit={handleSubmit}>

          <label>Gender</label>

          <select
            name="Gender"
            value={formData.Gender}
            onChange={handleChange}
          >
            <option value="Male">Male</option>
            <option value="Female">Female</option>
          </select>

          <label>Hemoglobin</label>
          <input
            type="number"
            name="Hemoglobin"
            value={formData.Hemoglobin}
            onChange={handleChange}
            required
          />

          <label>MCH</label>
          <input
            type="number"
            name="MCH"
            value={formData.MCH}
            onChange={handleChange}
            required
          />

          <label>MCHC</label>
          <input
            type="number"
            name="MCHC"
            value={formData.MCHC}
            onChange={handleChange}
            required
          />

          <label>MCV</label>
          <input
            type="number"
            name="MCV"
            value={formData.MCV}
            onChange={handleChange}
            required
          />

          <button type="submit">

            {loading ? "Predicting..." : "Predict"}

          </button>

        </form>

        {result && (

          <div className="result">


          <h2
            className={
            result.status === 1
            ? "status-danger"
             : "status-normal"
           }
          >
           {result.prediction}
          </h2>


            <p><strong>Status:</strong> {result.status}</p>

            <p><strong>Advice:</strong> {result.advice}</p>

          </div>
        )}

      </div>

    </div>
  );
}

export default App;