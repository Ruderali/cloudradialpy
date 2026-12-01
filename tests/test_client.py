import base64

import pytest
import responses
from responses import matchers

from cloudradialpy import (
    CloudRadialAuthenticationError,
    CloudRadialClient,
    CloudRadialConfigurationError,
    CloudRadialNotFoundError,
    odata_quote,
)
from mspcore import NotFoundError

BASE = "https://api.us.cloudradial.com"


@pytest.fixture
def client():
    c = CloudRadialClient("pub", "priv", max_retries=0)
    c._sleep = lambda _s: None
    return c


def test_region_and_base_url():
    assert CloudRadialClient("a", "b", region="AU").base_url == "https://api.au.cloudradial.com"
    assert CloudRadialClient("a", "b", base_url="https://x.test/").base_url == "https://x.test"
    with pytest.raises(CloudRadialConfigurationError):
        CloudRadialClient("a", "b", region="mars")


def test_from_env_requires_keys():
    with pytest.raises(CloudRadialConfigurationError):
        CloudRadialClient.from_env(environ={})
    c = CloudRadialClient.from_env(
        environ={"CLOUDRADIAL_PUBLIC_KEY": "p", "CLOUDRADIAL_PRIVATE_KEY": "topsecret"}
    )
    assert c.base_url == BASE
    assert "topsecret" not in repr(c.auth)


@responses.activate
def test_basic_auth_header(client):
    expected = "Basic " + base64.b64encode(b"pub:priv").decode()
    responses.get(
        f"{BASE}/v2/odata/company",
        json={"value": []},
        match=[matchers.header_matcher({"Authorization": expected})],
    )
    assert client.list_companies() == []


@responses.activate
def test_odata_paging_follows_next_link(client):
    responses.get(
        f"{BASE}/v2/odata/company",
        json={
            "value": [{"companyId": 1, "name": "A"}],
            "@odata.nextLink": f"{BASE}/v2/odata/company?$skip=1",
        },
        match=[matchers.query_param_matcher({"$filter": "name ne 'x'"})],
    )
    responses.get(
        f"{BASE}/v2/odata/company",
        json={"value": [{"companyId": 2, "name": "B", "unknownField": True}]},
        match=[matchers.query_param_matcher({"$skip": "1"})],
    )
    companies = client.list_companies(filter="name ne 'x'")
    assert [c.company_id for c in companies] == [1, 2]
    assert companies[1].name == "B"


@responses.activate
def test_odata_accepts_bare_array(client):
    responses.get(f"{BASE}/v2/odata/endpoint", json=[{"companyEndpointId": 9, "companyId": 3}])
    endpoints = client.list_endpoints(company_id=3)
    assert endpoints[0].company_endpoint_id == 9
    assert responses.calls[0].request.params["$filter"] == "companyId eq 3"


@responses.activate
def test_get_unwraps_envelope(client):
    responses.get(
        f"{BASE}/v2/company/5",
        json={"success": True, "message": None, "data": {"companyId": 5, "name": "Acme"}},
    )
    assert client.get_company(5).name == "Acme"


@responses.activate
def test_errors_map_to_product_classes(client):
    responses.get(f"{BASE}/v2/company/404", json={"message": "nope"}, status=404)
    responses.get(f"{BASE}/v2/company/401", status=401)
    with pytest.raises(CloudRadialNotFoundError) as info:
        client.get_company(404)
    assert isinstance(info.value, NotFoundError)
    with pytest.raises(CloudRadialAuthenticationError):
        client.get_company(401)


@responses.activate
def test_role_assignments_page_number_paging(client):
    page1 = [{"roleAssignmentId": i} for i in range(100)]
    responses.get(
        f"{BASE}/v2/roleassignment",
        json={"success": True, "data": {"items": page1, "totalCount": 101}},
        match=[matchers.query_param_matcher({"page": "1", "pageSize": "100", "userId": "u1"})],
    )
    responses.get(
        f"{BASE}/v2/roleassignment",
        json={"success": True, "data": {"items": [{"roleAssignmentId": 100}], "totalCount": 101}},
        match=[matchers.query_param_matcher({"page": "2", "pageSize": "100", "userId": "u1"})],
    )
    assert len(client.list_role_assignments(user_id="u1")) == 101


@responses.activate
def test_flexible_assets_filters_and_traits(client):
    responses.get(
        f"{BASE}/v2/odata/flexibleasset",
        json={"value": [{"id": 1, "flexibleAssetTypeId": 7, "traitsJson": '{"ip": "10.0.0.1"}'}]},
    )
    assets = client.list_flexible_assets(type_id=7, company_id=2)
    assert assets[0].traits == {"ip": "10.0.0.1"}
    assert (
        responses.calls[0].request.params["$filter"]
        == "flexibleAssetTypeId eq 7 and companyId eq 2"
    )


@responses.activate
def test_m365_and_webhooks(client):
    responses.get(
        f"{BASE}/v2/m365/tenant",
        json={"success": True, "data": [{"microsoftTenantId": 1, "secureScore": 42.5}]},
    )
    responses.get(
        f"{BASE}/v2/action",
        json={"success": True, "data": [{"actionId": 3, "name": "Onboard", "isEnabled": True}]},
    )
    assert client.list_m365_tenants()[0].secure_score == 42.5
    action = client.list_webhook_actions()[0]
    assert action.name == "Onboard" and action.is_enabled is True


@responses.activate
def test_endpoint_custom_property_put(client):
    responses.put(
        f"{BASE}/v2/endpoint/SN%2F1/custom-property/Owner",
        json={"success": True, "data": {"name": "Owner", "value": "alice"}},
        match=[matchers.json_params_matcher({"name": "Owner", "value": "alice", "dataType": "string"})],
    )
    assert client.set_endpoint_custom_property("SN/1", "Owner", "alice")["value"] == "alice"


def test_odata_quote():
    assert odata_quote("O'Brien") == "'O''Brien'"
    assert odata_quote(True) == "true"
    assert odata_quote(3) == "3"
    assert odata_quote(None) == "null"
