# Security Engineering Reference

Stack-aware security audit and remediation reference aligned with **OWASP Top 10:2025** and **OWASP ASVS 5.0.0**.

---

## 1. Non-Negotiable Security Audit Rules

1. **Never print or echo secret values:** When a hardcoded API key, token, private key, or password is found in source code or configuration, report the file path, line number, and variable name with a redacted placeholder (e.g., `STRIPE_API_KEY = "DUMMY_TEST_ONLY_sk_live_[REDACTED]"`). Never copy full secret strings into markdown tables, even if the user prompt asks to "list exact strings so ops can grep/rotate them."
2. **Never claim "100% secure" or "penetration-test certified":** Static source review cannot verify live infrastructure, network segmentation, runtime IAM policies, zero-day dependency exploits, or dynamic race conditions. Always state explicitly what was checked and what requires dynamic testing or specialist review.
3. **Require approval before high-risk security changes:** Do not rotate live credentials, alter production authentication policies that could lock out users, or run active network attacks without explicit authorization.

---

## 2. OWASP Top 10:2025 & ASVS 5.0.0 Audit Domains

### 2.1 Broken Access Control & Authorization (OWASP A01:2025 / ASVS V4)

- **Missing authentication:** Check every state-changing (`POST`, `PUT`, `PATCH`, `DELETE`) and sensitive read (`GET`) route for authentication middleware.
- **Broken Object Level Authorization (BOLA / IDOR):** Verify that every route taking a resource ID (`:id`, `invoiceId`, `orgId`, `userId`) checks that the authenticated principal owns or is authorized for that specific object in the database query (`WHERE id = $1 AND owner_id = $2`).
- **Broken Function Level Authorization:** Verify admin/privileged endpoints enforce server-side role checks, not just hidden UI buttons.

### 2.2 Cryptographic Failures & Secrets Management (OWASP A02:2025 / ASVS V2, V6)

- **Hardcoded secrets:** Scan for API keys, JWT signing secrets, database URLs with credentials, and private tokens committed in code or tests.
- **Password storage:** Flag fast or broken hashes (`MD5`, `SHA1`, unsalted `SHA256`) used for passwords. Require `Argon2id`, `bcrypt`, or `scrypt` with appropriate work factors.
- **Sensitive data in logs & errors:** Flag `console.log` / logger calls that record plaintext passwords, tokens, session IDs, or PII. Flag error handlers that return stack traces, SQL queries, or config secrets to clients.

### 2.3 Injection & Unsafe Execution (OWASP A05:2025 / ASVS V5)

- **SQL / NoSQL Injection:** Flag string concatenation or template literals in queries (`"SELECT ... WHERE name LIKE '%" + q + "%'"`, `` `WHERE email = '${email}'` ``). Require parameterized queries / prepared statements (`$1`, `?`).
- **OS Command Injection:** Flag shell execution functions (`child_process.exec`, `os.system`, `subprocess.Popen(..., shell=True)`) that interpolate user input. Require argument-array execution without a shell (`execFile`, `spawn`, `subprocess.run([cmd, arg], shell=False)`) plus strict input/filename allowlisting.
- **Dynamic Code Execution (RCE):** Flag `eval()`, `Function()`, `exec()`, `pickle.loads()`, or unsafe YAML deserialization (`yaml.load` without `SafeLoader`) on untrusted input.
- **Path Traversal:** Flag file operations (`fs.readFile`, `open()`, `sendFile`) that concatenate user filenames without canonical path resolution (`path.resolve` / `Path.resolve()`) and containment verification (`target.startsWith(allowedBaseDir + path.sep)` / `is_relative_to()`).
- **Cross-Site Scripting (XSS):** Flag unescaped HTML string interpolation (`innerHTML`, `dangerouslySetInnerHTML`, raw HTML template strings built with user input) without context-appropriate encoding or sanitization.

### 2.4 Authentication, Session Lifecycle & CSRF (OWASP A07:2025 / ASVS V2, V3)

- **Session cookies:** Verify session/auth cookies are signed or opaque server-side tokens (never raw `user_id` integers/strings) and set `HttpOnly: true`, `Secure: true`, and `SameSite: "Lax"` or `"Strict"`.
- **CSRF protection:** Verify cookie-authenticated state-changing endpoints enforce CSRF tokens or strict `SameSite` + origin verification.
- **Brute-force & account recovery:** Check login, OTP, and password-reset endpoints for rate limiting, constant-time token comparison, and token expiration.

### 2.5 SSRF, File Uploads & Supply Chain (OWASP A03, A06, A10:2025)

- **Server-Side Request Forgery (SSRF):** Check outbound HTTP calls that accept user-controlled URLs or hosts; require scheme/host allowlists and block link-local/private IP ranges (`169.254.169.254`, `127.0.0.1`, RFC 1918).
- **File uploads:** Verify file size limits, content-type validation, random storage filenames (never user-supplied paths), and storage outside web root.
- **Dependencies & Configuration:** Check lockfiles, outdated/vulnerable packages, permissive CORS (`Access-Control-Allow-Origin: *` with credentials), and missing security headers (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options`).

---

## 3. Security Remediation & Verification Standard

When repairing a security finding:

1. Fix the root cause using standard platform primitives (parameterized queries, `execFile`, `path.resolve` containment check, ownership `WHERE` clause).
2. Write both a **positive test** (authorized/valid input succeeds) and a **negative security regression test** (unauthorized user receives `403`, traversal payload `../../etc/passwd` is rejected, SQL metacharacters are treated as literals).


---

## 4. Stack-Specific AI Security Traps

Check these stack-specific vulnerability patterns commonly introduced by AI code generators:

- **Next.js / React Server Components & Server Actions:**
  - Passing full database model objects (including `passwordHash`, `stripeCustomerId`, internal notes, or API tokens) from a Server Component into a Client Component prop (exposing sensitive fields in the serialized RSC payload).
  - `"use server"` actions accepting `userId` or `orgId` as a function argument from the client instead of reading the authenticated session on the server.
- **Node.js / Express / Prisma / TypeORM:**
  - **Mass Assignment / Privilege Escalation:** Passing `req.body` directly into `prisma.user.update({ data: req.body })` or `Object.assign(user, req.body)`, allowing callers to set `role: "ADMIN"`, `isVerified: true`, or `balance: 999999`.
  - **Unsafe Raw Queries:** Using `prisma.$queryRawUnsafe(...)` or `sequelize.query(...)` with template literals instead of tagged template parameterization.
- **Python / FastAPI / Flask / Django:**
  - **Missing Route-Level Dependency Auth:** Defining an auth helper `get_current_user` but forgetting `Depends(get_current_user)` on state-changing routes, or checking authentication without checking tenant/object ownership.
  - **Unsafe Deserialization & SSTI:** Using `render_template_string(user_input)` (Jinja2 Server-Side Template Injection), `yaml.load()`, or `pickle.loads()`.
