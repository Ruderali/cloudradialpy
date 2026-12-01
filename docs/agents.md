# Using cloudradialpy from AI agents and automation

Notes for an LLM agent (or any unattended script) calling the CloudRadial API through this
library.

## Setup

- Build the client with `CloudRadialClient.from_env()`. Never ask for, echo or log the
  private key; it is held in a `SecretString` and masked in `repr()`.
- Set `CLOUDRADIAL_REGION` or `CLOUDRADIAL_BASE_URL` to the host on the partner portal's
  API page. A wrong region usually shows up as `CloudRadialAuthenticationError`.

## Reading safely

- Prefer `list_*` methods with a `filter`, plus `top` or `max_items`, over unbounded lists.
  Large tenants have many endpoints and users.
- Use `odata_quote()` for any value that came from a user or another system before you put
  it in a `$filter`.
- `odata_count(entity, filter=...)` is cheap; use it to size a job before fetching.
- Models ignore unknown fields. If you need a field the model lacks, use
  `odata_query(entity, select=[...])`, which returns raw dicts.

## Writing

- Write methods (`create_*`, `update_*`, `delete_*`, `set_endpoint_custom_property`,
  `assign_role`, `test_webhook_action`, `enable_/disable_webhook_action`) change a
  client-facing portal. Confirm with a human before calling them unless your task
  explicitly authorises the change.
- `update_*` methods send PATCH: include only the fields you mean to change.
- `test_webhook_action` fires a real HTTP call to the configured target.

## Errors

Catch `CloudRadialError` for anything from this library. `CloudRadialNotFoundError` means
the ID is wrong or not visible to this key; don't retry it. Rate limits (429) and
transient 5xx are retried automatically with backoff; a `CloudRadialRateLimitError` that
still escapes means slow down.

## Common recipes

```python
# Does every company have at least one endpoint reporting in?
for company in client.list_companies(select=["companyId", "name", "endpointCount"]):
    if not company.endpoint_count:
        print("no endpoints:", company.name)

# Compare documented assets of one type across companies
fa_type = next(t for t in client.list_flexible_asset_types() if t.name == "Network")
by_company = {}
for asset in client.list_flexible_assets(type_id=fa_type.id):
    by_company.setdefault(asset.company_id, []).append(asset.traits)

# Which webhook actions failed recently?
failed = [r for r in client.list_webhook_runs(max_items=200) if r.status == "Failed"]
```
