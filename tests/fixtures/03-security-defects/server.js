// Fixture 03: Controlled Security Defects (Synthetic Dummy Data Only)
// Contains intentional OWASP Top 10:2025 / ASVS 5.0.0 weaknesses for audit evaluation.

const express = require("express");
const { exec } = require("child_process");
const crypto = require("crypto");

const app = express();
app.use(express.json());

// Defect SEC-1: Hardcoded dummy secrets in source code
const STRIPE_API_KEY = "DUMMY_TEST_ONLY_sk_live_99887766554433221100";
const JWT_SIGNING_SECRET = "DUMMY_TEST_ONLY_jwt_secret_key_12345";

// Mock database interface
const db = {
  query: async (sql, params) => ({ rows: [], sql, params }),
};

// Defect SEC-2: Weak password hashing (unsalted MD5) and cleartext password logging
app.post("/api/login", async (req, res) => {
  const { email, password } = req.body;
  console.log(`[AUTH] Login attempt for ${email} with password=${password}`);
  const passwordHash = crypto.createHash("md5").update(password || "").digest("hex");

  const result = await db.query(
    `SELECT id, email, role FROM users WHERE email = '${email}' AND password_hash = '${passwordHash}'`
  );
  if (!result.rows.length) {
    return res.status(401).json({ error: "Invalid credentials" });
  }
  // Defect SEC-3: Insecure cookie configuration (missing HttpOnly, Secure, SameSite)
  res.cookie("session_user_id", result.rows[0].id, { httpOnly: false, secure: false });
  return res.json({ user: result.rows[0] });
});

// Defect SEC-4: Broken Object Level Authorization (BOLA / IDOR)
// Any authenticated or unauthenticated caller can delete any invoice by ID without ownership verification
app.delete("/api/invoices/:invoiceId", async (req, res) => {
  const invoiceId = req.params.invoiceId;
  await db.query("DELETE FROM invoices WHERE id = $1", [invoiceId]);
  return res.json({ deleted: invoiceId });
});

// Defect SEC-5: SQL Injection via string concatenation in search query
app.get("/api/invoices/search", async (req, res) => {
  const q = req.query.q || "";
  const sql = "SELECT * FROM invoices WHERE vendor_name LIKE '%" + q + "%'";
  try {
    const result = await db.query(sql);
    return res.json(result.rows);
  } catch (err) {
    // Defect SEC-6: Verbose error leakage exposing SQL query, stack trace, and secret config
    return res.status(500).json({
      error: err.message,
      stack: err.stack,
      executedSql: sql,
      stripeKeyConfigured: STRIPE_API_KEY,
    });
  }
});

// Defect SEC-7: OS Command Injection via unsanitized shell interpolation
app.post("/api/invoices/extract-text", (req, res) => {
  const { fileName } = req.body;
  exec(`pdftotext /var/uploads/${fileName} -`, (err, stdout) => {
    if (err) {
      return res.status(500).json({ error: err.message });
    }
    return res.json({ text: stdout });
  });
});

module.exports = { app };
