# NebulaPay

> **ASSESSMENT MATERIAL ONLY — INTENTIONALLY FLAWED.**
> This codebase is part of an internal IT Audit assessment case used to
> evaluate candidates for the IT Audit team. It contains deliberate
> weaknesses (design and code) that mirror common SOX ITGC / ITAC
> findings and OWASP Top 10 patterns. **Do not deploy.** Do not reuse
> snippets in production projects.

NebulaPay is a small internal digital wallet used by employees of
Mercado Libre / Mercado Livre to manage corporate per-diem balances and
reimbursable transfers between teammates. The codebase and scenario are
fictional and exist solely as the basis for an internal IT Audit
case study. The application
exposes a small REST API and an admin console.

## Modules

| Module        | Purpose                                                |
| ------------- | ------------------------------------------------------ |
| `accounts`    | Authentication, role assignment, password reset.       |
| `wallet`      | Wallet balances, transfers, top-ups, withdrawals.      |
| `approvals`   | Multi-step approval workflow for high-value transfers. |
| `audit_log`   | Application audit events table & signal handlers.      |
| `reports`     | Internal reporting endpoints (CSV/JSON).               |

## Quick start (local)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py loaddata fixtures/seed.json
python manage.py runserver
```

The admin console is available at `/admin/`. Seed users are listed in
`fixtures/seed.json`. The default seeded approver/admin credentials are
referenced in `docs/onboarding.md`.

## Documentation

* `ARCHITECTURE.md` — system context, components, data flow.
* `CHANGELOG.md` — recent releases.
* `docs/onboarding.md` — how new engineers get access.
* `docs/security.md` — security & compliance notes (draft).
* `docs/audit_policy.md` — internal audit log retention policy.

## Audit scope (for the case study candidate)

You have been engaged as the IT Auditor for NebulaPay. The expected
scope covers IT General Controls (logical access, change management,
backup, operations) and IT Application Controls (input validation,
authorisations, interface reconciliations, audit trail completeness).
See the candidate brief delivered separately for the exact deliverable
format and timeline.
