"""Webhook actions and their run history."""

from __future__ import annotations

from typing import Any, Optional

from ..models import WebhookAction, WebhookActionRun
from .odata import ODataMixin, unwrap, unwrap_items


class WebhookMixin(ODataMixin):
    """Outbound webhooks the portal fires (for example from catalog items)."""

    def list_webhook_actions(self) -> list[WebhookAction]:
        return WebhookAction.from_list(unwrap_items(self.get("v2/action")))

    def get_webhook_action(self, action_id: int) -> WebhookAction:
        return self._get_model(f"v2/action/{action_id}", WebhookAction)

    def list_webhook_runs(self, *, max_items: Optional[int] = None) -> list[WebhookActionRun]:
        return self._paged_models("v2/action/run", WebhookActionRun, max_items=max_items)

    def get_webhook_run(self, run_id: int) -> Any:
        """Run detail including attempts (raw ``WebhookActionRunDetailResponse``)."""
        return unwrap(self.get(f"v2/action/run/{run_id}"))

    def get_webhook_run_summary(self) -> Any:
        return unwrap(self.get("v2/action/run/summary"))

    def test_webhook_action(self, action_id: int) -> Any:
        """Fire a test call for an action."""
        return unwrap(self.post(f"v2/action/{action_id}/test"))

    def enable_webhook_action(self, action_id: int) -> Any:
        return unwrap(self.post(f"v2/action/{action_id}/enable"))

    def disable_webhook_action(self, action_id: int) -> Any:
        return unwrap(self.post(f"v2/action/{action_id}/disable"))
