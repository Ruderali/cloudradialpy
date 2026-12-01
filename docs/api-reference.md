# API reference

`CloudRadialClient` is composed of one mixin per API domain on top of
`mspcore.HTTPClient`. Methods that list or get records return dataclass models from
`cloudradialpy.models`; write methods return the raw response `data`.

All `list_*` methods backed by OData accept the keyword arguments of
[`odata_query`](#odatamixin): `filter`, `select`, `expand`, `orderby`, `top`, `skip`,
`max_items`, `max_pages`, `params`.

## Construction

| Call | Notes |
|---|---|
| `CloudRadialClient(public_key, private_key, *, region="us", base_url=None, **kwargs)` | `kwargs`: `timeout`, `max_retries`, `retry_backoff_base`, `max_retry_wait`, `session`, `headers`, `verify` |
| `CloudRadialClient.from_env(prefix="CLOUDRADIAL", **overrides)` | Reads `<PREFIX>_PUBLIC_KEY`, `_PRIVATE_KEY`, `_REGION`, `_BASE_URL`, `_TIMEOUT`, `_MAX_RETRIES` |
| `region_url(region)` / `REGIONS` | Region → API host |

The client is a context manager (`with CloudRadialClient(...) as c:`).

## ODataMixin

| Method | Route | Returns |
|---|---|---|
| `odata_query(entity, *, filter, select, expand, orderby, top, skip, page_size, max_items, max_pages, params)` | `GET /v2/odata/{entity}` | lazy `mspcore.ODataPaginator` of dicts (`.all()`, `.first()`, iterate) |
| `odata_count(entity, *, filter)` | `GET /v2/odata/{entity}/$count` | `int` |
| `odata_metadata()` | `GET /v2/odata/$metadata` | CSDL XML `str` |
| `odata_entity_sets()` | `GET /v2/odata` | `list[str]` |

Helpers: `odata_params(...)` builds the `$`-prefixed query dict; `odata_quote(value)` renders
an OData literal (`'O''Brien'`, `true`, `null`).

## CompanyMixin

| Method | Route | Returns |
|---|---|---|
| `list_companies(*, filter, **query)` | `GET /v2/odata/company` | `list[Company]` |
| `get_company(company_id)` | `GET /v2/company/{id}` | `Company` |
| `find_company(name)` | OData `name eq` | `Company \| None` |
| `create_company(data)` | `POST /v2/company` | raw |
| `update_company(company_id, data)` | `PATCH /v2/company/{id}` | raw |
| `delete_company(company_id)` | `DELETE /v2/company/{id}` | raw |
| `list_company_groups(**query)` | `GET /v2/odata/companygroup` | `list[CompanyGroup]` |
| `get_company_group(company_group_id)` | `GET /v2/companygroup/{id}` | `CompanyGroup` |
| `list_company_group_members(company_group_id=None, **query)` | `GET /v2/odata/companygroupcompany` | `list[CompanyGroupMember]` |
| `add_company_to_group(company_group_id, company_id)` | `POST /v2/companygroupcompany` | raw |
| `remove_company_from_group(company_group_id, company_id)` | `DELETE /v2/companygroupcompany/{g}/{c}` | raw |

## UserMixin

| Method | Route | Returns |
|---|---|---|
| `list_users(company_id=None, *, filter, **query)` | `GET /v2/odata/user` | `list[User]` |
| `get_user(user_id)` | `GET /v2/user/{id}` | `User` |
| `find_user_by_email(email)` | OData `email eq` | `User \| None` |
| `create_user(data)` | `POST /v2/user` | raw |
| `update_user(user_id, data, company_id=None)` | `PATCH /v2/user/{id}` | raw |
| `delete_user(user_id, company_id=None)` | `DELETE /v2/user/{id}` | raw |
| `list_roles()` | `GET /v2/role` | `list[Role]` |
| `get_role(role_id)` | `GET /v2/role/{id}` | `Role` |
| `list_role_assignments(*, role_id, user_id, company_id, company_group_id, max_items)` | `GET /v2/roleassignment` (page/pageSize) | `list[RoleAssignment]` |
| `assign_role(data)` | `POST /v2/roleassignment` | raw |
| `remove_role_assignment(role_assignment_id)` | `DELETE /v2/roleassignment/{id}` | raw |

## EndpointMixin

| Method | Route | Returns |
|---|---|---|
| `list_endpoints(company_id=None, *, filter, **query)` | `GET /v2/odata/endpoint` | `list[Endpoint]` |
| `get_endpoint(endpoint_id)` | `GET /v2/endpoint/id/{id}` | `Endpoint` |
| `get_endpoint_by_serial(serial_number)` | `GET /v2/endpoint/{serial}` | `Endpoint` |
| `delete_endpoint(endpoint_id)` | `DELETE /v2/endpoint/id/{id}` | raw |
| `update_endpoint_warranty(serial_number)` | `POST /v2/endpoint/{serial}/update-warranty` | raw |
| `list_endpoint_applications(endpoint_id=None, **query)` | `GET /v2/odata/endpointapplication` | `list[EndpointApplication]` |
| `list_endpoint_custom_properties(**query)` | `GET /v2/odata/endpointcustomproperty` | `list[EndpointCustomProperty]` |
| `get_endpoint_custom_property(serial_number, name)` | `GET /v2/endpoint/{serial}/custom-property/{name}` | `EndpointCustomProperty` |
| `set_endpoint_custom_property(serial_number, name, value, data_type="string")` | `PUT` same | raw |
| `delete_endpoint_custom_property(serial_number, name)` | `DELETE` same | raw |

## FlexibleAssetMixin

| Method | Route | Returns |
|---|---|---|
| `list_flexible_asset_types(**query)` | `GET /v2/odata/flexibleassettype` | `list[FlexibleAssetType]` |
| `get_flexible_asset_type(type_id, *, include_fields=True)` | `GET /v2/flexible-asset-type/{id}` | `FlexibleAssetType` |
| `create_flexible_asset_type(data)` | `POST /v2/flexible-asset-type` | raw |
| `list_flexible_asset_fields(type_id=None, **query)` | `GET /v2/odata/flexibleassetfield` | `list[FlexibleAssetField]` |
| `create_flexible_asset_field(data)` | `POST /v2/flexible-asset-field` | raw |
| `list_flexible_assets(*, type_id, company_id, filter, **query)` | `GET /v2/odata/flexibleasset` | `list[FlexibleAsset]` |
| `get_flexible_asset(asset_id)` | `GET /v2/flexible-asset/{id}` | `FlexibleAsset` |
| `create_flexible_asset(data)` | `POST /v2/flexible-asset` | raw |
| `update_flexible_asset(asset_id, data)` | `PATCH /v2/flexible-asset/{id}` | raw |
| `delete_flexible_asset(asset_id)` | `DELETE /v2/flexible-asset/{id}` | raw |

`FlexibleAsset.traits` decodes `traits_json` to a dict. The IT Glue-compatible
`/compatibility/` routes are not wrapped.

## CatalogMixin

| Method | Route | Returns |
|---|---|---|
| `list_catalog_items(company_id=None, *, filter, **query)` | `GET /v2/odata/catalog` | `list[CatalogItem]` |
| `get_catalog_item(catalog_id)` | `GET /v2/catalog/{id}` | `CatalogItem` |
| `list_catalog_questions(catalog_id=None, **query)` | `GET /v2/odata/catalogquestion` | `list[CatalogQuestion]` (ordered by `order`) |
| `get_catalog_question(question_id, company_id=None)` | `GET /v2/catalogquestion/{id}` | `CatalogQuestion` |
| `create_catalog_item(data)` | `POST /v2/catalog` | raw |
| `update_catalog_item(catalog_id, data)` | `PATCH /v2/catalog/{id}` | raw |

## Microsoft365Mixin

| Method | Route | Returns |
|---|---|---|
| `list_licenses(company_id=None, **query)` | `GET /v2/odata/license` | `list[License]` |
| `get_license(license_id, company_id=None)` | `GET /v2/license/{id}` | `License` |
| `list_user_licenses(*, user_id, license_id, **query)` | `GET /v2/odata/userlicense` | `list[UserLicense]` |
| `list_m365_tenants()` | `GET /v2/m365/tenant` | `list[M365Tenant]` |
| `get_m365_secure_score(tenant_id)` | `GET /v2/m365/tenant/{id}/securescore` | raw |
| `list_m365_groups(company_id)` | `GET /v2/m365/company/{id}/group` | `list[M365Group]` |
| `list_m365_admin_roles(company_id)` | `GET /v2/m365/company/{id}/role` | `list[M365AdminRole]` |

## WebhookMixin

| Method | Route | Returns |
|---|---|---|
| `list_webhook_actions()` | `GET /v2/action` | `list[WebhookAction]` |
| `get_webhook_action(action_id)` | `GET /v2/action/{id}` | `WebhookAction` |
| `list_webhook_runs(*, max_items=None)` | `GET /v2/action/run` (page/pageSize) | `list[WebhookActionRun]` |
| `get_webhook_run(run_id)` | `GET /v2/action/run/{id}` | raw |
| `get_webhook_run_summary()` | `GET /v2/action/run/summary` | raw |
| `test_webhook_action(action_id)` | `POST /v2/action/{id}/test` | raw |
| `enable_webhook_action(action_id)` / `disable_webhook_action(action_id)` | `POST /v2/action/{id}/enable\|disable` | raw |

## Low-level

Inherited from `mspcore.HTTPClient`: `get`, `post`, `put`, `patch`, `delete`,
`request`, `request_raw`. Paths are relative to the region host, e.g.
`client.get("v2/audit/event", params={"companyId": 12})`. Single-record responses come
wrapped as `{"success", "message", "data"}`; `cloudradialpy.mixins.odata.unwrap()` strips it.

## Not wrapped yet

Courses and assessments, banners, media, dashboards, policies, articles, archive,
tokens, signal messages, audit log, breaches and feature sets. All are reachable with
`odata_query()` or the low-level methods.
