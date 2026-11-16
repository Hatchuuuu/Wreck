import React, { useMemo, useState } from "react";
import "./styles.css";

// WRECK Repaired Reference Implementation of Fixture 01 (`01-design-slop`)
// Product context: Clinical Laboratory Specimen & Chain-of-Custody Tracker
// Repairs applied:
// 1. Removed misplaced neon SaaS marketing banner, fake hospital logos, and 4 fabricated KPI cards.
// 2. Promoted the Active Chain-of-Custody Queue above the fold with real summary counters computed from `specimens`.
// 3. Wired `statOnly` filter toggle, accessible labeled barcode/patient search, and `acknowledgedIds` state.
// 4. Replaced non-semantic clickable div with native `<button type="button">` with `:focus-visible`.
// 5. Replaced identical 1.32:1 pastel status badges with high-contrast semantic status badges + text/icon prefixes.

export interface SpecimenRecord {
  id: string;
  patient: string;
  type: string;
  stat: boolean;
  tempC: number;
  maxTempC: number;
  status: "TEMP_EXCURSION" | "IN_TRANSIT" | "RECEIVED";
}

const INITIAL_SPECIMENS: SpecimenRecord[] = [
  { id: "SP-9041", patient: "J. Doe (DOB 1958-04-12)", type: "Blood Culture", stat: true, tempC: 11.4, maxTempC: 8.0, status: "TEMP_EXCURSION" },
  { id: "SP-9042", patient: "M. Chen (DOB 1983-11-02)", type: "CSF Panel", stat: true, tempC: 4.1, maxTempC: 8.0, status: "IN_TRANSIT" },
  { id: "SP-9043", patient: "A. Patel (DOB 1971-07-19)", type: "Coagulation Citrate", stat: false, tempC: 21.0, maxTempC: 25.0, status: "RECEIVED" },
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

export function ClinicalSpecimenDashboard() {
  const [specimens] = useState<SpecimenRecord[]>(INITIAL_SPECIMENS);
  const [statOnly, setStatOnly] = useState(false);
  const [searchQuery, setSearchQuery] = useState("");
  const [acknowledgedIds, setAcknowledgedIds] = useState<Record<string, boolean>>({});

  const excursionCount = useMemo(
    () => specimens.filter((s) => s.status === "TEMP_EXCURSION").length,
    [specimens]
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

  return (
    <main className="clinical-page">
      <header className="clinical-header">
        <div>
          <h1 className="clinical-title">Specimen Chain-of-Custody Queue</h1>
          <p className="clinical-subtitle">
            Shift handoff monitor — verify STAT arrivals and temperature excursions immediately.
          </p>
        </div>
        <dl className="summary-strip" aria-label="Live queue summary">
          <div className="summary-item summary-item-critical">
            <dt>Temp Excursions</dt>
            <dd className="tabular-num">{excursionCount}</dd>
          </div>
          <div className="summary-item">
            <dt>STAT Active</dt>
            <dd className="tabular-num">{statCount}</dd>
          </div>
          <div className="summary-item">
            <dt>Total Specimens</dt>
            <dd className="tabular-num">{specimens.length}</dd>
          </div>
        </dl>
      </header>

      <section className="clinical-toolbar" aria-label="Queue filters">
        <div className="search-field">
          <label htmlFor="specimen-search" className="field-label">
            Search barcode, patient, or specimen
          </label>
          <input
            id="specimen-search"
            type="search"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="e.g. SP-9041 or Blood Culture"
            className="search-input"
          />
        </div>

        <div className="toolbar-actions">
          <button
            type="button"
            className={`btn-secondary ${statOnly ? "btn-active" : ""}`}
            aria-pressed={statOnly}
            onClick={() => setStatOnly((prev) => !prev)}
          >
            {statOnly ? "Showing STAT Only" : "Filter STAT Only"}
          </button>
        </div>
      </section>

      <section className="table-container" aria-labelledby="queue-heading">
        <h2 id="queue-heading" className="sr-only">
          Active Specimens ({filteredSpecimens.length})
        </h2>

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
          <table className="specimen-table">
            <thead>
              <tr>
                <th scope="col">ID</th>
                <th scope="col">Priority</th>
                <th scope="col">Patient</th>
                <th scope="col">Specimen</th>
                <th scope="col">Current Temp</th>
                <th scope="col">Status</th>
                <th scope="col">Action</th>
              </tr>
            </thead>
            <tbody>
              {filteredSpecimens.map((row) => {
                const meta = STATUS_META[row.status];
                const isAcked = Boolean(acknowledgedIds[row.id]);
                return (
                  <tr
                    key={row.id}
                    className={
                      row.status === "TEMP_EXCURSION" ? "row-excursion" : ""
                    }
                  >
                    <td className="tabular-num font-mono">{row.id}</td>
                    <td>
                      {row.stat ? (
                        <span className="stat-pill">STAT</span>
                      ) : (
                        <span className="routine-label">Routine</span>
                      )}
                    </td>
                    <td>{row.patient}</td>
                    <td>{row.type}</td>
                    <td className="tabular-num">
                      {row.tempC.toFixed(1)}°C{" "}
                      <span className="temp-limit">
                        (max {row.maxTempC.toFixed(1)}°C)
                      </span>
                    </td>
                    <td>
                      <span className={meta.badgeClass}>{meta.label}</span>
                    </td>
                    <td>
                      <button
                        type="button"
                        className="btn-action"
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
        )}
      </section>
    </main>
  );
}
