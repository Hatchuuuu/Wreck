import React, { useMemo, useState } from "react";
import "./styles.css";

// WRECK Repaired Reference Implementation of Fixture 01 (`01-design-slop`)
// Product context: Clinical Laboratory Specimen & Chain-of-Custody Tracker
// Repairs applied:
// 1. Removed misplaced neon SaaS marketing banner, fake hospital logos, and 4 fabricated KPI cards.
// 2. Promoted the Active Chain-of-Custody Queue above the fold with restrained dark architectural craft.
// 3. Wired `statOnly` filter toggle, explicit labeled barcode/patient search, and `acknowledgedIds` state.
// 4. Replaced non-semantic clickable div with native `<button type="button">` with `:focus-visible`.
// 5. Replaced identical 1.32:1 pastel status badges with WCAG AAA semantic badges (>11.9:1 contrast).

export interface SpecimenRecord {
  id: string;
  patient: string;
  dob: string;
  type: string;
  stat: boolean;
  tempC: number;
  maxTempC: number;
  status: "TEMP_EXCURSION" | "IN_TRANSIT" | "RECEIVED";
}

const INITIAL_SPECIMENS: SpecimenRecord[] = [
  {
    id: "SP-9041",
    patient: "J. Doe",
    dob: "DOB 1958-04-12",
    type: "Blood Culture",
    stat: true,
    tempC: 11.4,
    maxTempC: 8.0,
    status: "TEMP_EXCURSION",
  },
  {
    id: "SP-9042",
    patient: "M. Chen",
    dob: "DOB 1983-11-02",
    type: "CSF Panel",
    stat: true,
    tempC: 4.1,
    maxTempC: 8.0,
    status: "IN_TRANSIT",
  },
  {
    id: "SP-9043",
    patient: "A. Patel",
    dob: "DOB 1971-07-19",
    type: "Coagulation Citrate",
    stat: false,
    tempC: 21.0,
    maxTempC: 25.0,
    status: "RECEIVED",
  },
];

const STATUS_META: Record<
  SpecimenRecord["status"],
  { label: string; badgeClass: string }
> = {
  TEMP_EXCURSION: {
    label: "! CRITICAL: TEMP EXCURSION",
    badgeClass: "status-badge status-badge-critical",
  },
  IN_TRANSIT: {
    label: "IN TRANSIT",
    badgeClass: "status-badge status-badge-transit",
  },
  RECEIVED: {
    label: "RECEIVED",
    badgeClass: "status-badge status-badge-received",
  },
};

function StatusDot({ status }: { status: SpecimenRecord["status"] }) {
  const fill =
    status === "TEMP_EXCURSION"
      ? "#f87171"
      : status === "IN_TRANSIT"
      ? "#60a5fa"
      : "#4ade80";
  return (
    <svg width="7" height="7" viewBox="0 0 8 8" fill="none" aria-hidden="true">
      <circle cx="4" cy="4" r="3.5" fill={fill} />
    </svg>
  );
}

export function ClinicalSpecimenDashboard() {
  const [specimens] = useState<SpecimenRecord[]>(INITIAL_SPECIMENS);
  const [statOnly, setStatOnly] = useState(false);
  const [searchQuery, setSearchQuery] = useState("");
  const [acknowledgedIds, setAcknowledgedIds] = useState<Record<string, boolean>>({});

  const activeExcursions = useMemo(
    () =>
      specimens.filter(
        (s) => s.status === "TEMP_EXCURSION" && !acknowledgedIds[s.id]
      ),
    [specimens, acknowledgedIds]
  );
  const statCount = useMemo(
    () => specimens.filter((s) => s.stat).length,
    [specimens]
  );

  const filteredSpecimens = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return specimens.filter((row) => {
      if (statOnly && !row.stat) return false;
      if (!q) return true;
      return (
        row.id.toLowerCase().includes(q) ||
        row.patient.toLowerCase().includes(q) ||
        row.type.toLowerCase().includes(q)
      );
    });
  }, [specimens, statOnly, searchQuery]);

  const handleAcknowledge = (id: string) => {
    setAcknowledgedIds((prev) => ({ ...prev, [id]: true }));
  };

  const leadExcursion = activeExcursions[0];

  return (
    <div className="clinical-shell">
      <aside className="clinical-sidebar" aria-label="Laboratory navigation">
        <div>
          <div className="sidebar-brand">
            <div className="brand-lockup">
              <span className="brand-mark" aria-hidden="true">
                <svg width="11" height="11" viewBox="0 0 16 16" fill="none">
                  <path
                    d="M8 2.5V13.5M2.5 8H13.5"
                    stroke="currentColor"
                    strokeWidth="2.3"
                    strokeLinecap="round"
                  />
                </svg>
              </span>
              <span className="brand-title">LabOps</span>
            </div>
            <span className="brand-env">Shift B</span>
          </div>

          <p className="sidebar-group-label">Monitor</p>
          <ul className="sidebar-nav">
            <li className="nav-item nav-item-active">
              <span className="nav-item-label">
                <svg width="13" height="13" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                  <rect x="2" y="2.5" width="12" height="11" rx="2" stroke="currentColor" strokeWidth="1.5" />
                  <path d="M5 6.5H11M5 9.5H9" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
                </svg>
                Custody Queue
              </span>
              {activeExcursions.length > 0 && (
                <span className="nav-count tabular-num">{activeExcursions.length}</span>
              )}
            </li>
            <li className="nav-item">
              <span className="nav-item-label">
                <svg width="13" height="13" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                  <path d="M2.5 11.5L6 8L8.5 10.5L13.5 4.5" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" />
                </svg>
                Cold-Chain Log
              </span>
            </li>
            <li className="nav-item">
              <span className="nav-item-label">
                <svg width="13" height="13" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                  <circle cx="8" cy="8" r="5.5" stroke="currentColor" strokeWidth="1.5" />
                  <path d="M8 5V8.2L10 9.6" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
                </svg>
                STAT Priorities
              </span>
            </li>
          </ul>

          <p className="sidebar-group-label">Compliance</p>
          <ul className="sidebar-nav">
            <li className="nav-item">
              <span className="nav-item-label">
                <svg width="13" height="13" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                  <path d="M4 2.5H10L12.5 5V13.5H4V2.5Z" stroke="currentColor" strokeWidth="1.5" strokeLinejoin="round" />
                </svg>
                HL7 Audit Trail
              </span>
            </li>
            <li className="nav-item">
              <span className="nav-item-label">
                <svg width="13" height="13" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                  <path d="M3 5H13M3 11H13M6 3V7M10 9V13" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
                </svg>
                Thresholds
              </span>
            </li>
          </ul>
        </div>

        <div className="sidebar-footer">
          <div className="operator-card">
            <span className="operator-avatar" aria-hidden="true">MV</span>
            <div>
              <div className="operator-name">M. Vance, CLS</div>
              <div className="operator-role">Pathology Receiving</div>
            </div>
          </div>
        </div>
      </aside>

      <div className="clinical-main">
        <header className="clinical-topbar">
          <div className="topbar-breadcrumb">
            <span>Pathology Receiving</span>
            <span>/</span>
            <strong>Chain-of-Custody Queue</strong>
          </div>
          <div className="topbar-status">
            <span className="status-dot-live" aria-hidden="true" />
            <span>Cold-Chain Spec 2.0–8.0 °C</span>
          </div>
        </header>

        <main className="clinical-page">
          <div className="clinical-header">
            <div>
              <h1 className="clinical-title">Specimen Chain-of-Custody Queue</h1>
              <p className="clinical-subtitle">
                Verify STAT arrivals and resolve temperature excursions before shift sign-off.
              </p>
            </div>
            <button
              type="button"
              className={`btn-filter-pill ${statOnly ? "btn-active" : ""}`}
              aria-pressed={statOnly}
              onClick={() => setStatOnly((prev) => !prev)}
            >
              <span className="pill-dot" aria-hidden="true" />
              {statOnly ? "Showing STAT Only" : `Filter STAT Only (${statCount})`}
            </button>
          </div>

          <dl className="summary-strip" aria-label="Live queue summary">
            <div className="summary-item summary-item-critical">
              <div className="summary-head">
                <dt>Active Excursions</dt>
                <span className="summary-icon-badge" aria-hidden="true">
                  <svg width="11" height="11" viewBox="0 0 16 16" fill="none">
                    <path d="M8 2L14 13H2L8 2Z" stroke="#f87171" strokeWidth="1.6" strokeLinejoin="round" />
                  </svg>
                </span>
              </div>
              <dd className="tabular-num">{activeExcursions.length}</dd>
              <span className="summary-meta summary-meta-critical">
                {leadExcursion ? `${leadExcursion.id} · +${(leadExcursion.tempC - leadExcursion.maxTempC).toFixed(1)}°C over limit` : "All units within threshold"}
              </span>
            </div>

            <div className="summary-item">
              <div className="summary-head">
                <dt>STAT Active</dt>
                <span className="summary-icon-badge" aria-hidden="true">
                  <svg width="11" height="11" viewBox="0 0 16 16" fill="none">
                    <circle cx="8" cy="8" r="5.5" stroke="currentColor" strokeWidth="1.5" />
                    <path d="M8 5V8.2" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
                  </svg>
                </span>
              </div>
              <dd className="tabular-num">{statCount}</dd>
              <span className="summary-meta">Urgent handling required</span>
            </div>

            <div className="summary-item">
              <div className="summary-head">
                <dt>Total Specimens</dt>
                <span className="summary-icon-badge" aria-hidden="true">
                  <svg width="11" height="11" viewBox="0 0 16 16" fill="none">
                    <path d="M2.5 5.5L8 2.5L13.5 5.5L8 8.5L2.5 5.5Z" stroke="currentColor" strokeWidth="1.5" strokeLinejoin="round" />
                    <path d="M2.5 9.5L8 12.5L13.5 9.5" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" />
                  </svg>
                </span>
              </div>
              <dd className="tabular-num">{specimens.length}</dd>
              <span className="summary-meta">Live Shift B custody count</span>
            </div>
          </dl>

          {leadExcursion && (
            <div className="telemetry-card" role="alert">
              <div className="telemetry-copy">
                <div className="telemetry-label">
                  <span>Excursion Sensor Trace · {leadExcursion.id} ({leadExcursion.type})</span>
                </div>
                <div className="telemetry-value-row tabular-num">
                  <span className="telemetry-value">
                    {leadExcursion.tempC.toFixed(1)}°C
                  </span>
                  <span className="telemetry-note">
                    Exceeds {leadExcursion.maxTempC.toFixed(1)}°C ceiling — acknowledge custody below
                  </span>
                </div>
              </div>
              <svg className="telemetry-svg" viewBox="0 0 220 44" fill="none" aria-hidden="true">
                <line x1="0" y1="22" x2="220" y2="22" stroke="#2b2e3a" strokeDasharray="3 3" strokeWidth="1" />
                <path
                  d="M4 34 C42 33, 72 30, 108 26 C138 22, 165 16, 212 8"
                  stroke="#a1a1aa"
                  strokeWidth="1.5"
                  strokeLinecap="round"
                />
                <circle cx="212" cy="8" r="3.5" fill="#f87171" stroke="#0b0c0e" strokeWidth="1.5" />
              </svg>
            </div>
          )}

          <section className="table-container" aria-labelledby="queue-heading">
            <h2 id="queue-heading" className="sr-only">
              Active Specimens ({filteredSpecimens.length})
            </h2>

            <div className="clinical-toolbar" role="search" aria-label="Queue filters">
              <div className="search-field">
                <label htmlFor="specimen-search" className="field-label">
                  Search
                </label>
                <div className="search-input-wrap">
                  <svg className="search-icon" width="13" height="13" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                    <circle cx="7" cy="7" r="4.5" stroke="currentColor" strokeWidth="1.5" />
                    <path d="M10.5 10.5L13.8 13.8" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
                  </svg>
                  <input
                    id="specimen-search"
                    type="search"
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    placeholder="Barcode, patient, or specimen..."
                    className="search-input"
                  />
                </div>
              </div>
              <span className="toolbar-caption tabular-num">
                Showing {filteredSpecimens.length} of {specimens.length} specimens
              </span>
            </div>

            {filteredSpecimens.length === 0 ? (
              <div className="empty-state" role="status">
                <p>No specimens match the current filter.</p>
                <button
                  type="button"
                  className="btn-filter-pill"
                  onClick={() => {
                    setStatOnly(false);
                    setSearchQuery("");
                  }}
                >
                  Reset Filters
                </button>
              </div>
            ) : (
              <div className="table-scroll">
                <table className="specimen-table">
                  <thead>
                    <tr>
                      <th scope="col">Specimen</th>
                      <th scope="col">Patient</th>
                      <th scope="col">Current Temp</th>
                      <th scope="col">Status</th>
                      <th scope="col" className="col-right">Action</th>
                    </tr>
                  </thead>
                  <tbody>
                    {filteredSpecimens.map((row) => {
                      const meta = STATUS_META[row.status];
                      const isAcked = Boolean(acknowledgedIds[row.id]);
                      const isCritical = row.status === "TEMP_EXCURSION";
                      return (
                        <tr
                          key={row.id}
                          className={isCritical ? "row-excursion" : ""}
                        >
                          <td>
                            <div className="cell-primary">
                              <span className="tabular-num font-mono">{row.id}</span>
                              {row.stat ? (
                                <span className="stat-pill">STAT</span>
                              ) : (
                                <span className="routine-label">Routine</span>
                              )}
                            </div>
                            <div className="cell-secondary">{row.type}</div>
                          </td>
                          <td>
                            <div className="cell-primary">{row.patient}</div>
                            <div className="cell-secondary tabular-num">{row.dob}</div>
                          </td>
                          <td className="tabular-num">
                            <div className={isCritical ? "temp-critical" : ""}>
                              {row.tempC.toFixed(1)}°C
                            </div>
                            <div className="cell-secondary">Max {row.maxTempC.toFixed(1)}°C</div>
                          </td>
                          <td>
                            <span className={meta.badgeClass}>
                              <StatusDot status={row.status} />
                              {meta.label}
                            </span>
                          </td>
                          <td className="col-right">
                            <button
                              type="button"
                              className={`btn-action ${isCritical && !isAcked ? "btn-action-primary" : ""}`}
                              disabled={isAcked}
                              onClick={() => handleAcknowledge(row.id)}
                            >
                              {isAcked ? "Acknowledged" : "Acknowledge"}
                            </button>
                          </td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            )}
          </section>
        </main>
      </div>
    </div>
  );
}
