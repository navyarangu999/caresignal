import { useEffect, useState } from "react";
import axios from "axios";

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer
} from "recharts";

import "./App.css";

const API = "https://caresignal-api.onrender.com";

function App() {
  const [dashboard, setDashboard] = useState(null);
  const [selectedPatient, setSelectedPatient] = useState(null);
  const [intelligence, setIntelligence] = useState(null);

  const [fdaData, setFdaData] = useState(null);
  const [fdaLoading, setFdaLoading] = useState(false);

  const [error, setError] = useState("");

  useEffect(() => {
    loadDashboard();
  }, []);

  const loadDashboard = async () => {
    try {
      setError("");

      const response = await axios.get(
        `${API}/executive-dashboard`
      );

      setDashboard(response.data);

      if (response.data.priorityPatients.length > 0) {
        loadPatient(
          response.data.priorityPatients[0].patientId
        );
      }
    } catch (error) {
      console.error(error);
      setError("Unable to load CareSignal data.");
    }
  };

  const loadPatient = async (patientId) => {
    try {
      setError("");
      setFdaData(null);

      const response = await axios.get(
        `${API}/patients/${patientId}/intelligence`
      );

      setSelectedPatient(response.data.patient);
      setIntelligence(response.data);
    } catch (error) {
      console.error(error);
      setError("Unable to load patient intelligence.");
    }
  };

  const loadMedicationIntelligence = async (drugName) => {
    try {
      setFdaLoading(true);
      setFdaData(null);

      const response = await axios.get(
        `${API}/medications/${encodeURIComponent(
          drugName
        )}/intelligence`
      );

      setFdaData(response.data);
    } catch (error) {
      console.error(error);

      setFdaData({
        found: false,
        message: "FDA information could not be loaded."
      });
    } finally {
      setFdaLoading(false);
    }
  };

  if (error) {
    return (
      <div className="center-screen">
        <h2>CareSignal</h2>
        <p>{error}</p>
      </div>
    );
  }

  if (!dashboard || !selectedPatient || !intelligence) {
    return (
      <div className="center-screen">
        Loading CareSignal...
      </div>
    );
  }

  const analysis = intelligence.priorityAnalysis;

  return (
    <div className="app">

      <header className="topbar">
        <div>
          <div className="brand">CareSignal</div>

          <div className="brand-subtitle">
            Patient Risk Intelligence from Clinical Data
          </div>
        </div>

        <div className="status-pill">
          <span className="status-dot"></span>
          Operational
        </div>
      </header>

      <main className="page">

        <section className="hero">
          <p className="eyebrow">
            EXECUTIVE INTELLIGENCE
          </p>

          <h1>Clinical Command Center</h1>

          <p>
            Turn longitudinal patient records into
            explainable prioritization signals.
          </p>
        </section>

        <section className="metric-grid">

          <div className="metric">
            <span>Total Patients</span>
            <strong>
              {dashboard.population.totalPatients}
            </strong>
          </div>

          <div className="metric high">
            <span>High Priority</span>
            <strong>
              {dashboard.population.highPriority}
            </strong>
          </div>

          <div className="metric moderate">
            <span>Moderate Priority</span>
            <strong>
              {dashboard.population.moderatePriority}
            </strong>
          </div>

          <div className="metric">
            <span>Rising Glucose</span>
            <strong>
              {dashboard.populationSignals.risingGlucose}
            </strong>
          </div>

        </section>

        <section className="brief">
          <p className="eyebrow">
            CARESIGNAL BRIEF
          </p>

          <h2>What needs attention?</h2>

          <p>
            {dashboard.executiveBrief}
          </p>
        </section>

        <section className="workspace">

          <aside className="patient-list">

            <p className="eyebrow">
              PRIORITY PATIENTS
            </p>

            {dashboard.priorityPatients.map(
              (patient) => (
                <button
                  key={patient.patientId}
                  className={
                    selectedPatient.patientId ===
                    patient.patientId
                      ? "patient-row selected"
                      : "patient-row"
                  }
                  onClick={() =>
                    loadPatient(patient.patientId)
                  }
                >
                  <div>
                    <strong>{patient.name}</strong>

                    <span>
                      {patient.patientId} · Age{" "}
                      {patient.age}
                    </span>
                  </div>

                  <div
                    className={`mini-score ${patient.priorityLevel.toLowerCase()}`}
                  >
                    {patient.priorityScore}
                  </div>
                </button>
              )
            )}

          </aside>

          <section className="patient-content">

            <div className="patient-header card">

              <div>
                <p className="eyebrow">
                  PATIENT INTELLIGENCE
                </p>

                <h2>
                  {selectedPatient.name}
                </h2>

                <p className="muted">
                  {selectedPatient.patientId}
                  {" · "}
                  {selectedPatient.age} years
                  {" · "}
                  {selectedPatient.gender}
                </p>

                <p className="source">
                  Source:{" "}
                  {selectedPatient.sourceSystem}
                </p>
              </div>

              <div
                className={`score-circle ${analysis.level.toLowerCase()}`}
              >
                <strong>
                  {analysis.score}
                </strong>

                <span>/100</span>

                <small>
                  {analysis.level}
                </small>
              </div>

            </div>

            <div className="two-column">

              <div className="card">
                <p className="eyebrow">
                  GLUCOSE TREND
                </p>

                <ResponsiveContainer
                  width="100%"
                  height={230}
                >
                  <LineChart
                    data={
                      selectedPatient.labHistory
                    }
                  >
                    <XAxis dataKey="date" />
                    <YAxis />
                    <Tooltip />

                    <Line
                      type="monotone"
                      dataKey="glucose"
                      strokeWidth={3}
                    />
                  </LineChart>
                </ResponsiveContainer>

                <div className="trend-footer">
                  {
                    analysis.trends.glucose
                      .start
                  }
                  {" → "}
                  {
                    analysis.trends.glucose
                      .latest
                  }

                  <strong>
                    {
                      analysis.trends.glucose
                        .direction
                    }
                  </strong>
                </div>
              </div>

              <div className="card">
                <p className="eyebrow">
                  CHOLESTEROL TREND
                </p>

                <ResponsiveContainer
                  width="100%"
                  height={230}
                >
                  <LineChart
                    data={
                      selectedPatient.labHistory
                    }
                  >
                    <XAxis dataKey="date" />
                    <YAxis />
                    <Tooltip />

                    <Line
                      type="monotone"
                      dataKey="cholesterol"
                      strokeWidth={3}
                    />
                  </LineChart>
                </ResponsiveContainer>

                <div className="trend-footer">
                  {
                    analysis.trends
                      .cholesterol.start
                  }
                  {" → "}
                  {
                    analysis.trends
                      .cholesterol.latest
                  }

                  <strong>
                    {
                      analysis.trends
                        .cholesterol.direction
                    }
                  </strong>
                </div>
              </div>

            </div>

            <div className="two-column">

              <div className="card">

                <p className="eyebrow">
                  WHY THIS PRIORITY SCORE?
                </p>

                <div className="reason-list">
  {analysis.reasons.length === 0 ? (
    <div className="reason no-risk">
      <span>✓</span>
      No elevated priority signals detected
    </div>
  ) : (
    analysis.reasons.map((reason) => (
      <div
        className="reason"
        key={reason}
      >
        <span>→</span>
        {reason}
      </div>
    ))
  )}
</div>

              </div>

              <div className="card">

                <p className="eyebrow">
                  CLINICAL BRIEF
                </p>

                <p className="clinical-summary">
                  {intelligence.summary}
                </p>

              </div>

            </div>

            <div className="card">

              <p className="eyebrow">
                CONDITIONS
              </p>

              <div className="tags">
                {selectedPatient.conditions.map(
                  (condition) => (
                    <span
                      className="tag"
                      key={condition}
                    >
                      {condition}
                    </span>
                  )
                )}
              </div>

            </div>

            <div className="card">

              <div className="section-heading">
                <div>
                  <p className="eyebrow">
                    MEDICATION INTELLIGENCE
                  </p>

                  <h3>
                    Current medications
                  </h3>
                </div>

                <span className="fda-source">
                  Powered by openFDA
                </span>
              </div>

              {selectedPatient.medications.map(
                (medication) => (
                  <div
                    className="medication-row"
                    key={medication.name}
                  >
                    <div>
                      <strong>
                        {medication.name}
                      </strong>

                      <span>
                        {medication.dosage}
                        {" · "}
                        {medication.frequency}
                      </span>
                    </div>

                    <button
                      className="fda-button"
                      onClick={() =>
                        loadMedicationIntelligence(
                          medication.name
                        )
                      }
                    >
                      View FDA Intelligence
                    </button>
                  </div>
                )
              )}

              {fdaLoading && (
                <div className="fda-panel">
                  Loading FDA drug label...
                </div>
              )}

              {fdaData && !fdaLoading && (
                <div className="fda-panel">

                  {!fdaData.found ? (
                    <p>
                      {fdaData.message}
                    </p>
                  ) : (
                    <>
                      <div className="fda-header">
                        <div>
                          <p className="eyebrow">
                            LIVE FDA DATA
                          </p>

                          <h3>
                            {
                              fdaData.identity
                                .genericName
                            }
                          </h3>
                        </div>

                        <span className="live-badge">
                          LIVE
                        </span>
                      </div>

                      <div className="fda-meta">
                        <div>
                          <span>Brand</span>
                          <strong>
                            {fdaData.identity
                              .brandName ||
                              "Not listed"}
                          </strong>
                        </div>

                        <div>
                          <span>Route</span>
                          <strong>
                            {fdaData.identity
                              .route ||
                              "Not listed"}
                          </strong>
                        </div>

                        <div>
                          <span>Manufacturer</span>
                          <strong>
                            {fdaData.identity
                              .manufacturer ||
                              "Not listed"}
                          </strong>
                        </div>

                        <div>
                          <span>RxCUI</span>
                          <strong>
                            {fdaData.identity
                              .rxCui ||
                              "Not listed"}
                          </strong>
                        </div>
                      </div>

                      <FdaSection
                        title="Indications & Usage"
                        text={
                          fdaData.fdaLabel
                            .indicationsAndUsage
                        }
                      />

                      <FdaSection
                        title="Warnings"
                        text={
                          fdaData.fdaLabel
                            .warnings
                        }
                      />

                      <FdaSection
                        title="Adverse Reactions"
                        text={
                          fdaData.fdaLabel
                            .adverseReactions
                        }
                      />

                      <div className="provenance">
                        Source:{" "}
                        {
                          fdaData.provenance
                            .source
                        }
                      </div>
                    </>
                  )}

                </div>
              )}

            </div>

            <div className="card">

              <p className="eyebrow">
                DATA PROVENANCE
              </p>

              {intelligence.provenance.map(
                (item) => (
                  <div
                    className="provenance-row"
                    key={item.data}
                  >
                    <strong>
                      {item.data}
                    </strong>

                    <span>
                      {item.source}
                    </span>

                    <small>
                      {item.lastUpdated}
                    </small>
                  </div>
                )
              )}

            </div>

            <div className="disclaimer">
              {intelligence.disclaimer}
            </div>

          </section>

        </section>

      </main>
    </div>
  );
}


function FdaSection({ title, text }) {
  if (!text) {
    return null;
  }

  return (
    <div className="fda-section">
      <h4>{title}</h4>
      <p>{text}</p>
    </div>
  );
}


export default App;