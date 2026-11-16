"""
Hospital Blood Bank Unit Reservation & Cross-Match Service.
Built under WRECK Mode 3 ("Build Without Slop") guardrails:
- Exact integer milliliters (`volume_ml: int`) — no floating-point volume math.
- Deterministic RBC ABO/Rh compatibility verification.
- Atomic state validation (expiration, minimum volume, existing reservation ownership).
- Context-appropriate, XSS-safe, WCAG 2.2 AA semantic HTML status badge rendering (zero vanity AI metrics).
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date
import html
from typing import Literal

BloodType = Literal["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"]
UnitStatus = Literal["AVAILABLE", "RESERVED", "QUARANTINED"]

VALID_BLOOD_TYPES: frozenset[str] = frozenset(
    {"O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"}
)

# Packed Red Blood Cell (pRBC) recipient -> compatible donor blood types
RBC_COMPATIBLE_DONORS: dict[str, frozenset[str]] = {
    "O-": frozenset({"O-"}),
    "O+": frozenset({"O-", "O+"}),
    "A-": frozenset({"O-", "A-"}),
    "A+": frozenset({"O-", "O+", "A-", "A+"}),
    "B-": frozenset({"O-", "B-"}),
    "B+": frozenset({"O-", "O+", "B-", "B+"}),
    "AB-": frozenset({"O-", "A-", "B-", "AB-"}),
    "AB+": frozenset({"O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"}),
}


class BloodBankError(ValueError):
    """Base domain error for blood bank reservation failures."""


class IncompatibleBloodTypeError(BloodBankError):
    """Raised when donor unit ABO/Rh type is incompatible with the recipient."""


class UnitUnavailableError(BloodBankError):
    """Raised when a unit is expired, already reserved, quarantined, or insufficient in volume."""


@dataclass(frozen=True)
class BloodUnit:
    unit_id: str
    blood_type: BloodType
    volume_ml: int
    expires_on: date
    status: UnitStatus = "AVAILABLE"
    reserved_for_patient_id: str | None = None
    reserved_by_clinician_id: str | None = None

    def __post_init__(self) -> None:
        if not self.unit_id or not self.unit_id.strip():
            raise ValueError("unit_id must be a non-empty string")
        if self.blood_type not in VALID_BLOOD_TYPES:
            raise ValueError(f"Invalid ABO/Rh blood_type: {self.blood_type!r}")
        if not isinstance(self.volume_ml, int) or isinstance(self.volume_ml, bool) or self.volume_ml <= 0:
            raise ValueError("volume_ml must be a positive integer (exact milliliters)")
        if not isinstance(self.expires_on, date):
            raise ValueError("expires_on must be a datetime.date instance")


def is_rbc_compatible(donor_type: str, recipient_type: str) -> bool:
    """Return True if a donor RBC unit can be safely transfused to recipient_type."""
    if donor_type not in VALID_BLOOD_TYPES:
        raise ValueError(f"Invalid donor blood type: {donor_type!r}")
    if recipient_type not in VALID_BLOOD_TYPES:
        raise ValueError(f"Invalid recipient blood type: {recipient_type!r}")
    return donor_type in RBC_COMPATIBLE_DONORS[recipient_type]


def reserve_blood_unit(
    unit: BloodUnit,
    *,
    patient_id: str,
    recipient_blood_type: str,
    clinician_id: str,
    as_of_date: date,
    min_volume_ml: int = 250,
) -> BloodUnit:
    """
    Validate compatibility, expiration, volume, and availability before reserving a blood unit.
    Returns a new immutable BloodUnit in RESERVED state.
    """
    if not patient_id or not patient_id.strip():
        raise ValueError("patient_id is required")
    if not clinician_id or not clinician_id.strip():
        raise ValueError("clinician_id is required for chain-of-custody audit")
    if not isinstance(min_volume_ml, int) or isinstance(min_volume_ml, bool) or min_volume_ml <= 0:
        raise ValueError("min_volume_ml must be a positive integer")

    if unit.expires_on < as_of_date:
        raise UnitUnavailableError(
            f"Unit {unit.unit_id} expired on {unit.expires_on.isoformat()} (as_of={as_of_date.isoformat()})"
        )
    if unit.status != "AVAILABLE" or unit.reserved_for_patient_id is not None:
        raise UnitUnavailableError(
            f"Unit {unit.unit_id} is not available (current status: {unit.status})"
        )
    if unit.volume_ml < min_volume_ml:
        raise UnitUnavailableError(
            f"Unit {unit.unit_id} volume ({unit.volume_ml} mL) is below required minimum ({min_volume_ml} mL)"
        )
    if not is_rbc_compatible(unit.blood_type, recipient_blood_type):
        raise IncompatibleBloodTypeError(
            f"ABO/Rh mismatch: donor unit {unit.blood_type} is incompatible with recipient {recipient_blood_type}"
        )

    return replace(
        unit,
        status="RESERVED",
        reserved_for_patient_id=patient_id.strip(),
        reserved_by_clinician_id=clinician_id.strip(),
    )


def render_unit_badge_html(unit: BloodUnit, *, as_of_date: date) -> str:
    """
    Render a semantic, XSS-escaped, WCAG 2.2 AA status badge for a blood unit.
    Uses explicit text prefixes + semantic CSS classes (never color alone, zero vanity metrics).
    """
    safe_id = html.escape(unit.unit_id, quote=True)
    safe_type = html.escape(unit.blood_type, quote=True)
    safe_exp = html.escape(unit.expires_on.isoformat(), quote=True)

    is_expired = unit.expires_on < as_of_date
    if is_expired:
        badge_class = "bb-badge bb-badge-critical"
        status_label = "! EXPIRED — DO NOT ISSUE"
        detail = f"Expired {safe_exp}"
    elif unit.status == "QUARANTINED":
        badge_class = "bb-badge bb-badge-critical"
        status_label = "! QUARANTINED"
        detail = f"Exp {safe_exp}"
    elif unit.status == "RESERVED":
        badge_class = "bb-badge bb-badge-reserved"
        safe_patient = html.escape(unit.reserved_for_patient_id or "UNKNOWN", quote=True)
        status_label = "RESERVED"
        detail = f"Patient {safe_patient} · Exp {safe_exp}"
    else:
        badge_class = "bb-badge bb-badge-available"
        status_label = "AVAILABLE"
        detail = f"Exp {safe_exp}"

    return (
        f'<div class="{badge_class}" role="group" aria-label="Blood unit {safe_id} status">'
        f'<span class="bb-unit-id tabular-num">{safe_id}</span> '
        f'<strong class="bb-blood-type">{safe_type}</strong> '
        f'<span class="bb-volume tabular-num">{unit.volume_ml} mL</span> '
        f'<span class="bb-status-text">[{status_label}]</span> '
        f'<span class="bb-detail">{detail}</span>'
        f"</div>"
    )
