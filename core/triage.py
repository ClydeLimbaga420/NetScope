"""Pick the one active troubleshooting issue from an existing diagnostic report."""

from __future__ import annotations

from typing import Any, Mapping

from core.checks.descriptors import CHECK_DESCRIPTORS
from core.models import (
    LAYER_LABELS,
    LAYER_ORDER,
    CheckResult,
    DiagnosticReport,
    Status,
)

ACTIVE_STATUSES = frozenset({Status.WARN, Status.FAIL, Status.ERROR})

_LAYER_RANK = {layer.value: index for index, layer in enumerate(LAYER_ORDER)}
_DESCRIPTOR_RANK = {descriptor.id: index for index, descriptor in enumerate(CHECK_DESCRIPTORS)}
_DESCRIPTORS_BY_ID = {descriptor.id: descriptor for descriptor in CHECK_DESCRIPTORS}


def _report_data(report: Any) -> dict[str, Any]:
    if isinstance(report, DiagnosticReport):
        return report.to_dict(include_snapshot=False)
    if isinstance(report, Mapping):
        return dict(report)
    return {}


def _results(report: Any) -> list[CheckResult]:
    results: list[CheckResult] = []
    for item in _report_data(report).get("results", []):
        if not isinstance(item, Mapping):
            continue
        try:
            results.append(CheckResult.from_dict(dict(item)))
        except (KeyError, TypeError, ValueError):
            continue
    return results


def _fix_map(fixes: Any) -> dict[str, dict[str, Any]]:
    if fixes is None:
        return {}
    if isinstance(fixes, Mapping):
        items: Any = fixes.values()
    else:
        items = getattr(fixes, "entries", fixes)
    mapping: dict[str, dict[str, Any]] = {}
    for item in items or []:
        if isinstance(item, Mapping):
            fix_id = str(item.get("id") or "")
            mapping[fix_id] = dict(item)
            continue
        fix_id = str(getattr(item, "id", "") or "")
        if not fix_id:
            continue
        mapping[fix_id] = {
            "id": fix_id,
            "name": str(getattr(item, "name", fix_id) or fix_id),
            "detection_only": bool(getattr(item, "detection_only", False)),
        }
    return mapping


def _descriptor(result_id: str) -> Any:
    descriptor = _DESCRIPTORS_BY_ID.get(result_id)
    if descriptor is not None:
        return descriptor
    for candidate in CHECK_DESCRIPTORS:
        if result_id == candidate.id or result_id.startswith(f"{candidate.id}-"):
            return candidate
    return None


def _matching_fixes(result: CheckResult, fixes: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    matched: list[dict[str, Any]] = []
    for fix_id in result.fix_ids:
        fix = fixes.get(fix_id)
        if fix is not None:
            matched.append(fix)
    return matched


def select_current_issue(report: Any, fixes: Any = None) -> dict[str, Any] | None:
    """Return the highest-priority active result, using only collected evidence."""

    data = _report_data(report)
    fix_map = _fix_map(fixes)
    candidates: list[tuple[tuple[int, int, int, int, int, int], CheckResult, list[dict[str, Any]], Any]] = []

    for index, result in enumerate(_results(report)):
        if result.status not in ACTIVE_STATUSES:
            continue
        descriptor = _descriptor(result.id)
        matched_fixes = _matching_fixes(result, fix_map)
        actionable = any(not fix.get("detection_only") for fix in matched_fixes)
        rank = (
            -result.status.severity,
            _LAYER_RANK.get(result.layer.value, len(LAYER_ORDER)),
            _DESCRIPTOR_RANK.get(result.id, len(_DESCRIPTOR_RANK) + index),
            -int(actionable),
            -int(bool(matched_fixes)),
            index,
        )
        candidates.append((rank, result, matched_fixes, descriptor))

    if not candidates:
        return None

    _rank, result, matched_fixes, descriptor = min(candidates, key=lambda item: item[0])
    reasons = ["This is the most important active result from the latest check."]
    if descriptor is not None:
        reasons.append("It is the earliest check area that still needs attention.")
    if any(not fix.get("detection_only") for fix in matched_fixes):
        reasons.append("A repair is available for this problem.")

    return {
        "id": result.id,
        "title": (descriptor.title if descriptor is not None else None) or result.title or result.id,
        "description": (descriptor.description if descriptor is not None else "") or result.title,
        "layer": result.layer.value,
        "layer_label": LAYER_LABELS.get(result.layer, result.layer.value),
        "status": result.status.value,
        "needs_attention": result.status in (Status.FAIL, Status.ERROR),
        "message": result.message,
        "cause": result.cause,
        "evidence": result.evidence,
        "fix_ids": list(result.fix_ids),
        "fixes": matched_fixes,
        "detection_only": bool(result.detection_only or (matched_fixes and all(fix.get("detection_only") for fix in matched_fixes))),
        "checked_at": data.get("finished_at"),
        "why_selected": reasons,
    }


def current_issue_payload(report: Any, fixes: Any = None) -> dict[str, Any]:
    """Build the complete no-diagnosis response for the single-issue UI."""

    data = _report_data(report)
    if not data:
        return {
            "status": "no_report",
            "current_issue": None,
            "message": "No check has run yet. Run a check to find the current problem.",
        }

    issue = select_current_issue(data, fixes=fixes)
    summary = {
        "session_id": data.get("session_id"),
        "started_at": data.get("started_at"),
        "finished_at": data.get("finished_at"),
        "overall_status": data.get("overall_status"),
        "exit_code": data.get("exit_code"),
        "summary": dict(data.get("summary") or {}),
        "active_count": sum(
            1 for result in _results(data) if result.status in ACTIVE_STATUSES
        ),
    }
    if issue is None:
        return {
            "status": "ok",
            "current_issue": None,
            "message": "No problems found. Your network looks normal.",
            "report": summary,
        }
    return {
        "status": "ok",
        "current_issue": issue,
        "message": "One issue needs attention.",
        "report": summary,
    }
