# Changelog

## v0.9.4 — 2026-04-22
* Bumped `Django` to 4.2.x.
* Added `reports/admin_export` endpoint for finance.
* Fixed bug where transfers below 1 unit would round to zero.

## v0.9.3 — 2026-03-08
* Added approval workflow for transfers above `APPROVAL_THRESHOLD`.
* Email-based one-click approval link (token = UUID5 of tx id).
* Auto-approval re-enabled for "internal_test" group while we
  stabilise the workflow (to be removed after Q2).

## v0.9.2 — 2026-02-14
* Disabled the password expiry policy after a wave of support tickets.
  We'll bring it back once we add MFA.

## v0.9.1 — 2026-01-30
* Audit log retention reduced from 1 year to 90 days to save disk.

## v0.9.0 — 2026-01-12
* First internal release.
