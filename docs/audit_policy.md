# Audit log policy

## Scope

The `audit_log.AuditEvent` table records application-level events. It is
the source of truth for "who did what, when" within NebulaPay.

## Retention

Audit events are retained for **90 days** and then deleted by the
management command `manage.py purge_audit_log`, which runs every Sunday
at 03:00 UTC via cron on `ec2-1`.

## Captured events

| Event              | Captured? | Notes                                  |
| ------------------ | --------- | -------------------------------------- |
| Login (success)    | Yes       | Written by the login view.             |
| Login (failure)    | No        | Available in the debug log only.       |
| Transfer created   | Yes       | Via post_save signal.                  |
| Transfer approved  | Yes       | Written by the approvals view.         |
| Transfer rejected  | Yes       | Written by the approvals view.         |
| Role change        | Yes       | Written by the admin custom action.    |
| Direct ORM delete  | No        | Not handled.                           |
| Wallet top-up      | Yes       | Written by finance_ops top-up flow.    |

## Integrity controls

There are no application-level integrity controls on the table today
(no append-only enforcement, no hash chain). The DB user the application
connects with has full DML permissions on `audit_log_auditevent`.
