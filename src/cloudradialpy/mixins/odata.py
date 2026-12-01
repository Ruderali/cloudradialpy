"""Generic OData v4 query helper for ``/v2/odata/<entity>``.

Every CloudRadial entity set (company, user, endpoint, ...) is exposed under
``/v2/odata/`` and accepts the standard system query options. This mixin builds those
options and follows ``@odata.nextLink`` so the domain mixins only name an entity set and
a model.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Mapping
from typing import TYPE_CHECKING, Any, Optional, TypeVar, Union

from mspcore import ODataPaginator, PagePaginator

if TYPE_CHECKING:
    from mspcore import FromDictMixin

    M = TypeVar("M", bound=FromDictMixin)

ODATA_PREFIX = "v2/odata"


def _join(value: Union[str, Iterable[str], None]) -> Optional[str]:
    if value is None:
        return None
    if isinstance(value, str):
        return value
    return ",".join(value)


def odata_params(
    *,
    filter: Optional[str] = None,
    select: Union[str, Iterable[str], None] = None,
    expand: Union[str, Iterable[str], None] = None,
    orderby: Union[str, Iterable[str], None] = None,
    top: Optional[int] = None,
    skip: Optional[int] = None,
    count: Optional[bool] = None,
    search: Optional[str] = None,
    extra: Optional[Mapping[str, Any]] = None,
) -> dict[str, Any]:
    """Build an OData query-option dict (``$filter``, ``$select``, ...), dropping ``None``s.

    ``select``, ``expand`` and ``orderby`` take a comma-separated string or an iterable.
    """
    params: dict[str, Any] = {
        "$filter": filter,
        "$select": _join(select),
        "$expand": _join(expand),
        "$orderby": _join(orderby),
        "$top": top,
        "$skip": skip,
        "$count": None if count is None else str(count).lower(),
        "$search": search,
    }
    if extra:
        params.update(extra)
    return {k: v for k, v in params.items() if v is not None}


def odata_quote(value: Any) -> str:
    """Render a Python value as an OData literal (strings quoted with ``''`` escaping)."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    return "'" + str(value).replace("'", "''") + "'"


def _odata_items(body: Any) -> Any:
    # The service returns {"value": [...], "@odata.nextLink": ...}; the published spec
    # describes a bare array, so accept both.
    if isinstance(body, list):
        return body
    if isinstance(body, Mapping):
        return body.get("value")
    return None


class ODataMixin:
    """Low-level OData access. Mixed into :class:`~cloudradialpy.CloudRadialClient`."""

    if TYPE_CHECKING:

        def get(self, path: str, params: Optional[Mapping[str, Any]] = None, **kw: Any) -> Any:
            ...

        def request_raw(self, method: str, path: str, **kw: Any) -> Any:
            ...

    def odata_query(
        self,
        entity: str,
        *,
        filter: Optional[str] = None,
        select: Union[str, Iterable[str], None] = None,
        expand: Union[str, Iterable[str], None] = None,
        orderby: Union[str, Iterable[str], None] = None,
        top: Optional[int] = None,
        skip: Optional[int] = None,
        page_size: Optional[int] = None,
        max_items: Optional[int] = None,
        max_pages: Optional[int] = None,
        params: Optional[Mapping[str, Any]] = None,
    ) -> ODataPaginator:
        """Return a lazy paginator over ``/v2/odata/<entity>`` (raw dicts).

        Args:
            entity: Entity set name, e.g. ``"company"`` or ``"flexibleasset"``.
            filter: OData ``$filter`` expression, e.g. ``"companyId eq 12"``.
            select / expand / orderby: Field lists.
            top: ``$top``: caps the total returned by the server.
            skip: ``$skip``.
            page_size: Alias for ``top`` kept for symmetry with other mspcore clients.
            max_items / max_pages: Client-side stop conditions.
            params: Any extra query parameters.

        Iterate the result, or call ``.all()`` / ``.first()``.
        """
        query = odata_params(
            filter=filter,
            select=select,
            expand=expand,
            orderby=orderby,
            top=top if top is not None else page_size,
            skip=skip,
            extra=params,
        )
        return ODataPaginator(
            self,  # type: ignore[arg-type]
            f"{ODATA_PREFIX}/{entity}",
            params=query,
            items_key=_odata_items,
            max_items=max_items,
            max_pages=max_pages,
        )

    def odata_count(self, entity: str, *, filter: Optional[str] = None) -> int:
        """Return ``/v2/odata/<entity>/$count``, optionally filtered."""
        result = self.get(f"{ODATA_PREFIX}/{entity}/$count", params=odata_params(filter=filter))
        return int(result) if result is not None else 0

    def odata_metadata(self) -> str:
        """Return the raw CSDL XML from ``/v2/odata/$metadata``."""
        response = self.request_raw(
            "GET", f"{ODATA_PREFIX}/$metadata", headers={"Accept": "application/xml"}
        )
        return str(response.text)

    def odata_entity_sets(self) -> list[str]:
        """Names of the entity sets in the OData service document."""
        body = self.get(ODATA_PREFIX)
        return [item.get("name") or item.get("url") for item in _odata_items(body) or []]

    # ------------------------------------------------------------------ helpers

    def _odata_models(self, entity: str, model: type[M], **query: Any) -> list[M]:
        return [model.from_dict(item) for item in self.odata_query(entity, **query)]

    def _odata_iter(self, entity: str, model: type[M], **query: Any) -> Iterator[M]:
        for item in self.odata_query(entity, **query):
            yield model.from_dict(item)

    def _get_model(self, path: str, model: type[M], **kw: Any) -> M:
        return model.from_dict(unwrap(self.get(path, **kw)))

    def _paged_models(
        self,
        path: str,
        model: type[M],
        params: Optional[Mapping[str, Any]] = None,
        *,
        page_size: int = 100,
        max_items: Optional[int] = None,
    ) -> list[M]:
        """Page through a non-OData ``?page=&pageSize=`` endpoint with the API envelope."""
        paginator = PagePaginator(
            self,  # type: ignore[arg-type]
            path,
            params={k: v for k, v in (params or {}).items() if v is not None},
            page_size=page_size,
            items_key="data.items",
            total_key="data.totalCount",
            max_items=max_items,
        )
        return [model.from_dict(item) for item in paginator]


def unwrap(body: Any) -> Any:
    """Strip CloudRadial's ``{"success": ..., "message": ..., "data": ...}`` envelope."""
    if isinstance(body, Mapping) and "data" in body and "success" in body:
        return body["data"]
    return body


def unwrap_items(body: Any) -> list[Any]:
    """Unwrap the envelope, then return ``items`` of a page response or the list itself."""
    data = unwrap(body)
    if isinstance(data, Mapping):
        return list(data.get("items") or [])
    return list(data or [])
