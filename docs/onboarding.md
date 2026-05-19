# Onboarding

## Granting access

New engineers ask their manager to ping `#nebulapay-eng` on Slack. A
team lead then runs:

```bash
python manage.py shell -c "from django.contrib.auth.models import User; \
  u = User.objects.create_user('jdoe', email='jdoe@meli.example'); \
  u.profile.role='approver'; u.profile.save()"
```

There is no formal joiner/mover/leaver process tied to HRIS. When
someone leaves, IT removes their SSO seat; the NebulaPay user is
disabled later "when noticed".

## Seed accounts (local dev)

| Username     | Password      | Role        |
| ------------ | ------------- | ----------- |
| `alice`      | `Welcome123!` | employee    |
| `bob`        | `Welcome123!` | approver    |
| `carol`      | `Welcome123!` | finance_ops |
| `admin`      | `admin`       | admin       |
| `internal_qa`| `qatest`      | employee    |

> The `internal_qa` user is used by the regression test suite; with
> `NEBULAPAY_INTERNAL_TEST_BYPASS=1` in the environment, transfers it
> creates bypass the approval workflow.

## Promoting a user to approver

Promotions go through the Django admin (`/admin/accounts/profile/`).
Any `admin` can change any user's role; there is no second-person
review.
