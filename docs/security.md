# NebulaPay — Security Notes (draft)

> Owner: NebulaPay engineering. Last reviewed: 2025-09-30.

## Authentication

* Username + password, validated through Django's `authenticate` helper.
* MFA is supported by the model but not enforced.
* Password reset uses a 6-digit code sent by email.
* Sessions are valid for 30 days.

## Authorisation

* Four roles: `employee`, `approver`, `finance_ops`, `admin`.
* Role checks happen via the `@role_required` decorator. Multiple roles
  can be listed — the user must hold at least one of them to be granted
  access.

## Secrets

* Production secrets are stored in `.env` on each EC2 instance.
* The `.env.example` file documents the required variables; engineers
  copy it to `.env` and replace the placeholders.
* AWS credentials live in `.env` as `AWS_ACCESS_KEY_ID` and
  `AWS_SECRET_ACCESS_KEY`. Rotation cadence is "as needed".

## Logging

* Application logs go to `/var/log/nebulapay/app.log` on each EC2.
* The file is owned by `ec2-user` and the application writes to it.
* `logrotate` runs weekly, keeping the most recent 4 files.
* There is no SIEM integration today.

## Pending items

* [ ] Enforce MFA for `approver`, `finance_ops`, `admin`.
* [ ] Move secrets to AWS Secrets Manager.
* [ ] Add structured logging for failed logins.
* [ ] Threat model the approval workflow.
