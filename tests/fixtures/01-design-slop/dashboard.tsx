import React, { useState } from "react";
import "./styles.css";

// Fixture 01: Intentional AI Design Slop & UX Mismatch
// Product context: Clinical Laboratory Specimen & Chain-of-Custody Tracker
// Used by lab technicians during high-volume shift handoffs.

export function ClinicalSpecimenDashboard() {
  const [selectedTab, setSelectedTab] = useState("overview");

  const specimens = [
    { id: "SP-9041", patient: "J. Doe (DOB 1958-04-12)", type: "Blood Culture", stat: true, tempC: 11.4, maxTempC: 8.0, status: "TEMP_EXCURSION" },
    { id: "SP-9042", patient: "M. Chen (DOB 1983-11-02)", type: "CSF Panel", stat: true, tempC: 4.1, maxTempC: 8.0, status: "IN_TRANSIT" },
    { id: "SP-9043", patient: "A. Patel (DOB 1971-07-19)", type: "Coagulation Citrate", stat: false, tempC: 21.0, maxTempC: 25.0, status: "RECEIVED" },
  ];

  return (
    <div className="slop-page-wrapper">
      {/* Generic SaaS marketing hero inside an internal clinical tool */}
      <header className="neon-hero-banner">
        <div className="floating-orb orb-1" />
        <div className="floating-orb orb-2" />
        <span className="ai-sparkle-badge">✨ Powered by Next-Gen Quantum Bio-AI 4.0 ✨</span>
        <h1 className="hero-gradient-title">
          Supercharge Your Lab Specimen Synergy 10x Faster
        </h1>
        <p className="hero-subtitle-low-contrast">
          Unlock seamless omnichannel pathology workflows with hyper-scalable cloud magic.
        </p>
        <div className="fake-social-proof">
          <span>Trusted by 50,000+ Fortune 100 Hospitals:</span>
          <span className="fake-logo">ACME BioCorp</span>
          <span className="fake-logo">Globex Health</span>
          <span className="fake-logo">Initech Labs</span>
        </div>
      </header>

      {/* 4 repetitive decorative KPI cards with meaningless/fabricated metrics */}
      <section className="kpi-card-grid">
        <div className="glass-card card-variant-a">
          <div className="card-icon">🚀</div>
          <h3>Synergy Velocity</h3>
          <p className="big-number">+428.5%</p>
          <span className="trend-pill">↑ 99.2% vs last millisecond</span>
        </div>
        <div className="glass-card card-variant-b">
          <div className="card-icon">💎</div>
          <h3>AI Quantum Accuracy</h3>
          <p className="big-number">99.999%</p>
          <span className="trend-pill">Zero hallucinations guaranteed</span>
        </div>
        <div className="glass-card card-variant-c">
          <div className="card-icon">🔥</div>
          <h3>Specimen Vibes Score</h3>
          <p className="big-number">9.8 / 10</p>
          <span className="trend-pill">Top 1% globally</span>
        </div>
        <div className="glass-card card-variant-d">
          <div className="card-icon">🌈</div>
          <h3>Cloud Uptime Magic</h3>
          <p className="big-number">100.0%</p>
          <span className="trend-pill">✨ Always sparkling</span>
        </div>
      </section>

      {/* Decorative controls that look interactive but do nothing */}
      <div className="toolbar-mess">
        <button className="btn-neon-pill" onClick={() => {}}>
          Filter STAT Only
        </button>
        <button className="btn-square-harsh" onClick={() => {}}>
          Export HL7 Audit Log
        </button>
        <input
          type="text"
          placeholder="Search barcode..."
          className="unlabeled-search"
        />
      </div>

      {/* Actual critical specimen table buried below the fold with low contrast and pulsing animations */}
      <div className="nested-card-outer">
        <div className="nested-card-middle">
          <div className="nested-card-inner">
            <h2 className="table-heading-tiny">Active Chain-of-Custody Queue</h2>
            <table className="specimen-table">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Patient</th>
                  <th>Specimen</th>
                  <th>Current Temp</th>
                  <th>Status</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                {specimens.map((row) => (
                  <tr key={row.id} className="pulsing-row">
                    <td>{row.id}</td>
                    <td>{row.patient}</td>
                    <td>{row.type}</td>
                    <td>{row.tempC}°C (max {row.maxTempC}°C)</td>
                    <td>
                      {/* Same pastel badge style used for critical temperature excursion and normal status */}
                      <span className="pastel-status-badge">{row.status}</span>
                    </td>
                    <td>
                      <div className="fake-action-link">Acknowledge</div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
