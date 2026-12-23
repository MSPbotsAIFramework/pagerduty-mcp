"""Vendor wording and withheld fields for the spec-generated tools (read by generated.py)."""

# Keys never returned by ordinary tools, at any depth, and whatever include/filter/sort was asked.
DROP_FIELDS = (
    "integration_key", "routing_key", "routing_keys", "private_url_key", "http_cal_url", "web_cal_url", "calendar_urls",
    "secret", "secrets", "client_secret", "runbook_api_key", "api_key", "api_token", "password", "token",
    "access_token", "refresh_token", "authorization", "service_key", "integration_email",
)
DROP_PATTERN = r"secret|password|passwd|token|api_?key|routing_?key|integration_?key|private_url|cal_url|credential|service_key|integration_email"

SECRET_TOOLS = {
    "pagerduty_get_service_integration": "Returns the integration key of the service integration (anyone holding it can send events to the service).",
    "pagerduty_create_service_integration": "Returns the new integration's key (anyone holding it can send events to the service).",
    "pagerduty_list_orchestration_integrations": "Returns the routing keys of the event orchestration's integrations (anyone holding one can send events into it).",
    "pagerduty_get_orchestration_integration": "Returns the routing key of the event orchestration integration (anyone holding it can send events into it).",
    "pagerduty_post_orchestration_integration": "Returns the new integration's routing key (anyone holding it can send events into the orchestration).",
    "pagerduty_update_orchestration_integration": "Returns the integration's routing key (anyone holding it can send events into the orchestration).",
    "pagerduty_migrate_orchestration_integration": "Returns the migrated integration's routing key (anyone holding it can send events into the orchestration).",
    "pagerduty_regenerate_user_private_url_key": "Returns the user's new private calendar URL key; the old key stops working.",
    "pagerduty_create_oauth_client": "Returns the OAuth client secret of the new client (shown by PagerDuty only once).",
    "pagerduty_create_webhook_subscription": "Returns the webhook signing secret of the new subscription (shown by PagerDuty only once).",
    "pagerduty_create_automation_actions_runner": "Returns the runner's secret (shown by PagerDuty only once).",
}

EFFECTS = {
    "pagerduty_regenerate_user_private_url_key": "Changes: replaces the user's private calendar URL key; calendar feeds using the old URL stop working. Cannot be undone.",
    "pagerduty_test_webhook_subscription": "Changes: makes PagerDuty send a test event to the subscription's endpoint. Nothing is stored.",
    "pagerduty_delete_oauth_delegations": "Changes: revokes OAuth delegations; the revoked grants cannot be restored, the users must authorize again.",
}

# Analytics queries are POSTs that only read; the client may retry them like a GET.
READ_POST_KWARGS = {"read_only": True}

# Cursor and keyset paging (the generic hint only knows limit/offset and page style).
PAGING_PARAMS = (("limit", "cursor"), ("limit", "after"), ("limit", "offset"), ("limit", "page"))

# Every delete says what it does to the object; PagerDuty has no undelete call.
from .generated_ops import OPS as _OPS

EFFECTS.update({
    o["name"]: "Changes: deletes it from PagerDuty. This cannot be undone through the API; it would have to be created again."
    for o in _OPS if o["method"] == "DELETE" and o["name"] not in EFFECTS
})
