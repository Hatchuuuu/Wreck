import React, { useMemo, useState } from "react";
import "./styles.css";

// WRECK Repaired Reference Implementation of Fixture 01 (`01-design-slop`)
// Product context: Clinical Laboratory Specimen & Chain-of-Custody Tracker
// Repairs applied:
// 1. Removed misplaced neon SaaS marketing banner, fake hospital logos, and 4 fabricated KPI cards.
// 2. Promoted the Active Chain-of-Custody Queue above the fold with real summary counts and active excursion callout.
// 3. Wired `statOnly` filter toggle, explicit labeled barcode/patient search, and `acknowledgedIds` state.
// 4. Replaced non-semantic clickable div with native `<button type="button">` with `:focus-visible`.
// 5. Replaced identical 1.32:1 pastel status badges with high-contrast semantic badges + geometric icons + text prefixes.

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
  { label: string; badgeClass: string; barClass: string }
> = {
  TEMP_EXCURSION: {
    label: "! CRITICAL: TEMP EXCURSION",
    badgeClass: "status-badge status-badge-critical",
    barClass: "temp-bar-fill-critical",
  },
  IN_TRANSIT: {
    label: "IN TRANSIT",
    badgeClass: "status-badge status-badge-transit",
    barClass: "temp-bar-fill-transit",
  },
  RECEIVED: {
    label: "RECEIVED",
    badgeClass: "status-badge status-badge-received",
    barClass: "temp-bar-fill-received",
  },
};

function StatusIcon({ status }: { status: SpecimenRecord["status"] }) {
  if (status === "TEMP_EXCURSION") {
    return (
      <svg width="8" height="8" viewBox="0 0 8 8" fill="none" aria-hidden="true">
        <circle cx="4" cy="4" r="3.5" fill="#dc2626" />
      </svg>
    );
  }
  if (status === "IN_TRANSIT") {
    return (
      <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true">
        <circle cx="8" cy="8" r="6" stroke="currentColor" strokeWidth="1.6" />
        <path d="M8 4.8V8.2L10.3 9.6" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
      </svg>
    );
  }
  return (
    <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true">
      <path
        d="M3.2 8.4L6.4 11.4L12.8 4.6"
        stroke="currentColor"
        strokeWidth="1.8"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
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
    <div className="clinical-app">
      <nav className="clinical-topbar" aria-label="Workspace context">
        <div className="topbar-brand">
          <span className="brand-mark" aria-hidden="true">
            <svg width="12" height="12" viewBox="0 0 16 16" fill="none">
              <path d="M8 2.5V13.5M2.5 8H13.5" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" />
            </svg>
          </span>
          <span className="brand-org">Pathology Receiving</span>
          <span className="brand-sep" aria-hidden="true">/</span>
          <span className="brand-section">Chain-of-Custody</span>
        </div>

        <div className="topbar-meta">
          <span className="threshold-chip">Cold-Chain Target 2.0–8.0 °C</span>
          <span className="live-indicator">
            <span className="live-dot" aria-hidden="true" />
            Shift B Handoff
          </span>
        </div>
      </nav>

      <main className="clinical-page">
        <header className="clinical-header">
          <div>
            <h1 className="clinical-title">Specimen Chain-of-Custody Queue</h1>
            <p className="clinical-subtitle">
              Verify STAT arrivals and resolve cold-chain excursions before handoff sign-off.
            </p>
          </div>

          <dl className="summary-strip" aria-label="Live queue summary">
            <div className="summary-item summary-item-critical">
              <dt>Excursions</dt>
              <dd className="tabular-num">{activeExcursions.length}</dd>
            </div>
            <div className="summary-item">
              <dt>STAT Active</dt>
              <dd className="tabular-num">{statCount}</dd>
            </div>
            <div className="summary-item">
              <dt>Total</dt>
              <dd className="tabular-num">{specimens.length}</dd>
            </div>
          </dl>
        </header>

        {leadExcursion && (
          <div className="excursion-banner" role="alert">
            <div className="excursion-banner-info">
              <svg className="excursion-icon" width="17" height="17" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                <path d="M8 1.5L14.5 13H1.5L8 1.5Z" stroke="currentColor" strokeWidth="1.6" strokeLinejoin="round" />
                <path d="M8 6V9.2" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
                <circle cx="8" cy="11.3" r="0.8" fill="currentColor" />
              </svg>
              <div>
                <p className="excursion-heading">
                  Cold-chain excursion active on {leadExcursion.id} ({leadExcursion.type})
                </p>
                <p className="excursion-detail tabular-num">
                  Measured {leadExcursion.tempC.toFixed(1)}°C exceeds {leadExcursion.maxTempC.toFixed(1)}°C limit (+{(leadExcursion.tempC - leadExcursion.maxTempC).toFixed(1)}°C). Isolate unit and record sign-off below.
                </p>
              </div>
            </div>
            <span className="banner-tag">STAT · Quarantine</span>
          </div>
        )}

        <section className="table-container" aria-labelledby="queue-heading">
          <h2 id="queue-heading" className="sr-only">
            Active Specimens ({filteredSpecimens.length})
          </h2>

          <div className="clinical-toolbar" role="search" aria-label="Queue filters">
            <div className="search-field">
              <label htmlFor="specimen-search" className="field-label">
                Search queue
              </label>
              <div className="search-input-wrap">
                <svg className="search-icon" width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">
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

            <div className="toolbar-actions">
              <button
                type="button"
                className={`btn-secondary ${statOnly ? "btn-active" : ""}`}
                aria-pressed={statOnly}
                onClick={() => setStatOnly((prev) => !prev)}
              >
                <span className="filter-dot" aria-hidden="true" />
                {statOnly ? "Showing STAT Only" : `Filter STAT Only (${statCount})`}
              </button>
            </div>
          </div>

          {filteredSpecimens.length === 0 ? (
            <div className="empty-state" role="status">
              <p>No specimens match the current filter.</p>
              <button
                type="button"
                className="btn-secondary"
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
                    <th scope="col">Temperature</th>
                    <th scope="col">Status</th>
                    <th scope="col" className="col-right">Action</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredSpecimens.map((row) => {
                    const meta = STATUS_META[row.status];
                    const isAcked = Boolean(acknowledgedIds[row.id]);
                    const isCritical = row.status === "TEMP_EXCURSION";
                    const delta = row.tempC - row.maxTempC;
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
                          <div className={isCritical ? "temp-reading temp-reading-critical" : "temp-reading"}>
                            {row.tempC.toFixed(1)}°C{" "}
                            {delta > 0 && (
                              <span className="temp-delta">(+{delta.toFixed(1)}°C)</span>
                            )}
                          </div>
                          <div className="cell-secondary">Max {row.maxTempC.toFixed(1)}°C</div>
                          <div className="temp-bar-track" aria-hidden="true">
                            <div className={meta.barClass} />
                          </div>
                        </td>
                        <td>
                          <span className={meta.badgeClass}>
                            <StatusIcon status={row.status} />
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

          <footer className="table-footer">
            <span className="tabular-num">
              Showing {filteredSpecimens.length} of {specimens.length} specimens
            </span>
            <span>Cold-chain policy: 2.0–8.0 °C · HL7 audit trail active</span>
          </footer>
        </section>
      </main>
    </div>
  );
}
