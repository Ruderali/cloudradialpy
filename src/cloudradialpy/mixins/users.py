"""Portal users, roles and role assignments."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Optional

from ..models import Role, RoleAssignment, User
from .odata import ODataMixin, odata_quote, unwrap, unwrap_items


class UserMixin(ODataMixin):
    """Portal users (client contacts) and the role-based access model."""

    def list_users(
        self, company_id: Optional[int] = None, *, filter: Optional[str] = None, **query: Any
    ) -> list[User]:
        """List users, optionally for one company (combined with any ``filter``)."""
        clauses = [c for c in (filter,) if c]
        if company_id is not None:
            clauses.append(f"companyId eq {int(company_id)}")
        return self._odata_models(
            "user", User, filter=" and ".join(clauses) or None, **query
        )

    def get_user(self, user_id: str) -> User:
        return self._get_model(f"v2/user/{user_id}", User)

    def find_user_by_email(self, email: str) -> Optional[User]:
        found = self.list_users(filter=f"email eq {odata_quote(email)}", max_items=1)
        return found[0] if found else None

    def create_user(self, data: Mapping[str, Any]) -> Any:
        """Create a user from a ``UserRequest`` body."""
        return unwrap(self.post("v2/user", json=dict(data)))

    def update_user(self, user_id: str, data: Mapping[str, Any], company_id: Optional[int] = None) -> Any:
        params = {"companyId": company_id} if company_id is not None else None
        return unwrap(self.patch(f"v2/user/{user_id}", json=dict(data), params=params))

    def delete_user(self, user_id: str, company_id: Optional[int] = None) -> Any:
        params = {"companyId": company_id} if company_id is not None else None
        return unwrap(self.delete(f"v2/user/{user_id}", params=params))

    # ------------------------------------------------------------------ roles

    def list_roles(self) -> list[Role]:
        return Role.from_list(unwrap_items(self.get("v2/role")))

    def get_role(self, role_id: str) -> Role:
        return self._get_model(f"v2/role/{role_id}", Role)

    def list_role_assignments(
        self,
        *,
        role_id: Optional[str] = None,
        user_id: Optional[str] = None,
        company_id: Optional[int] = None,
        company_group_id: Optional[int] = None,
        max_items: Optional[int] = None,
    ) -> list[RoleAssignment]:
        return self._paged_models(
            "v2/roleassignment",
            RoleAssignment,
            {
                "roleId": role_id,
                "userId": user_id,
                "companyId": company_id,
                "companyGroupId": company_group_id,
            },
            max_items=max_items,
        )

    def assign_role(self, data: Mapping[str, Any]) -> Any:
        """Create a role assignment from a ``RoleAssignmentRequest`` body."""
        return unwrap(self.post("v2/roleassignment", json=dict(data)))

    def remove_role_assignment(self, role_assignment_id: int) -> Any:
        return unwrap(self.delete(f"v2/roleassignment/{role_assignment_id}"))
