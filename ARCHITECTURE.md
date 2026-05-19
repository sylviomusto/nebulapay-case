# NebulaPay — Architecture

## Context

NebulaPay is a single-tenant Django 4.2 application backed by
PostgreSQL. It is deployed in a single AWS account (`meli-nebulapay-prod`)
on a pair of EC2 instances behind an ALB. The same VPC hosts the
non-production environment; segregation is enforced by security groups
only — there is no separate AWS account for non-prod.

Email is delivered through SES. There is no SIEM in place; application
logs are written to `/var/log/nebulapay/app.log` on each instance and
rotated weekly via `logrotate`.

## Components

```
                ┌────────────────┐
                │   ALB (public) │
                └────────┬───────┘
                         │
                ┌────────▼───────┐
                │  Django app    │   ◄── runs as ec2-user
                │  (gunicorn)    │
                └────────┬───────┘
                         │
            ┌────────────┼────────────┐
            ▼            ▼            ▼
       PostgreSQL    Redis (sessions) SES (email)
```

## Domain model

* `User` — Django default user, extended via `accounts.Profile`
  (role, kyc_status, mfa_enabled).
* `Wallet` — balance, currency, owner.
* `Transaction` — amount, currency, sender_wallet, recipient_wallet,
  status (`pending`, `approved`, `rejected`, `processed`, `failed`),
  created_by, created_at, processed_at.
* `Approval` — transaction, approver, decision, decision_at.
* `AuditEvent` — actor, action, resource_type, resource_id, metadata,
  created_at.

## Roles

| Role          | Capability                                           |
| ------------- | ---------------------------------------------------- |
| `employee`    | Create transfers, view own wallet.                   |
| `approver`    | Approve transfers ≥ threshold.                       |
| `finance_ops` | Top-up wallets, trigger withdrawals.                 |
| `admin`       | Manage users and roles.                              |

## Transfer workflow

1. Employee creates a transfer (POST `/wallet/transfers/`).
2. If `amount < APPROVAL_THRESHOLD` → status `processed` immediately,
   balances updated.
3. If `amount >= APPROVAL_THRESHOLD` → status `pending`, an approval
   row is created, an email is sent to the approver group with a
   one-click approval link.
4. Approver clicks the link → status `approved` → background task
   moves balances → status `processed`.

## Change management

Releases are tagged in Git. The release engineer SSHs into each EC2,
pulls the tag and restarts gunicorn. There is no formal CAB; informal
peer review on PRs is the only gate. Emergency hotfixes can be pushed
directly to `main` by any maintainer.

## Backups

PostgreSQL is snapshotted nightly via RDS automated backups (retention
7 days). Restore is tested ad-hoc when needed.
