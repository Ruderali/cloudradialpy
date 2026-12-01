# cloudradialpy

A typed Python client for the [CloudRadial](https://www.cloudradial.com/) **v2 API**, the
client portal many MSPs put in front of their customers.

Use it to read and drive the portal from scripts: list client companies and users, check
endpoint inventory, read the service catalog, compare flexible assets against your
documentation platform, pull Microsoft 365 licence data, and inspect webhook actions.

Built on [`mspcore`](https://github.com/Ruderali/mspcore), so it shares retries, error
classes, pagination and model behaviour with the other clients in the family.

> Status: early (0.1). The MVP surface below is covered; the rest of the API is reachable
> through the generic OData helper and the low-level `get` / `post` / `patch` methods.

## Install

```bash
pip install git+https://github.com/Ruderali/cloudradialpy.git
```

Python 3.9+.

## Credentials

CloudRadial uses HTTP Basic auth with an API key pair.

1. Sign in to the CloudRadial **partner** portal as an administrator.
2. Go to **Partner → Settings → API**.
3. Create a key pair. Note the **public key** and the **private key** (the private key is
   shown once).
4. Note the API host shown on that page. It depends on your data region
   (`api.us.cloudradial.com`, and so on).

Give the key the least access your script needs, and store it in your secrets manager.

### Environment variables

| Variable | Required | Description |
|---|---|---|
| `CLOUDRADIAL_PUBLIC_KEY` | yes | API public key (Basic auth username) |
| `CLOUDRADIAL_PRIVATE_KEY` | yes | API private key (Basic auth password) |
| `CLOUDRADIAL_REGION` | no | `us` (default), `eu`, `uk`, `au` or `ca` |
| `CLOUDRADIAL_BASE_URL` | no | Full API host; overrides the region |
| `CLOUDRADIAL_TIMEOUT` | no | Per-request timeout in seconds (default 30) |
| `CLOUDRADIAL_MAX_RETRIES` | no | Retries on 429 / transient 5xx (default 3) |

`from_env(prefix="OTHER")` reads `OTHER_PUBLIC_KEY` and so on instead.

> The non-US region hosts follow CloudRadial's `api.<region>.cloudradial.com` pattern.
> If the host on your API settings page differs, pass it as `base_url`.

## Quick start

```python
from cloudradialpy import CloudRadialClient

client = CloudRadialClient.from_env()
# or: CloudRadialClient("public-key", "private-key", region="us")

for company in client.list_companies(orderby="name"):
    print(company.company_id, company.name)

acme = client.find_company("Acme Ltd")
users = client.list_users(company_id=acme.company_id)
devices = client.list_endpoints(company_id=acme.company_id, filter="isServer eq true")
```

### OData queries

Most collections live under `/v2/odata/<entity>` and accept `$filter`, `$select`,
`$orderby`, `$expand`, `$top` and `$skip`. Every `list_*` method passes these through, and
paging via `@odata.nextLink` is automatic.

```python
from cloudradialpy import odata_quote

client.list_users(filter=f"email eq {odata_quote('jo@example.com')}", select=["userId", "email"])

# Any entity set, as raw dicts, lazily paged:
for policy in client.odata_query("policy", top=50):
    ...

client.odata_count("endpoint", filter="companyId eq 12")
```

### Flexible assets

```python
types = {t.name: t for t in client.list_flexible_asset_types()}
for asset in client.list_flexible_assets(type_id=types["Network"].id, company_id=12):
    print(asset.name, asset.traits)   # traits_json decoded to a dict
```

### Microsoft 365 and licences

```python
for tenant in client.list_m365_tenants():
    print(tenant.name, tenant.secure_score_percentage)

for lic in client.list_licenses(company_id=12):
    print(lic.friendly_name, lic.consumed_units, "/", lic.enabled_units)
```

## Errors

All errors subclass `CloudRadialError`, and also the matching `mspcore` class, so code that
handles several clients can catch `mspcore.NotFoundError` and friends.

| Exception | When |
|---|---|
| `CloudRadialAuthenticationError` | 401: key pair rejected |
| `CloudRadialForbiddenError` | 403 |
| `CloudRadialNotFoundError` | 404 |
| `CloudRadialRateLimitError` | 429 after retries |
| `CloudRadialServerError` | 5xx after retries |
| `CloudRadialAPIError` | any other non-2xx |
| `CloudRadialConfigurationError` | missing keys, unknown region |

## Documentation

- [docs/api-reference.md](docs/api-reference.md): every client method.
- [docs/agents.md](docs/agents.md): guide for AI agents and automation using this library.
- [openapi-spec.json](openapi-spec.json): snapshot of CloudRadial's public v2 OpenAPI spec.

## Development

```bash
python -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/pytest
```

## License

MIT. Not affiliated with or endorsed by CloudRadial.
