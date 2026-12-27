"""Pure-stdlib NodeGrid, ParameterBounds, GridCell, GridLedger, OperationCostLedger, and Boundary Auto-Expansion."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Sequence


def utc_now_iso() -> str:
    """Return current UTC ISO-8601 timestamp."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def canonical_json(obj: Any) -> str:
    """Serialize any JSON-compatible object deterministically."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def canonical_sha256(obj: Any) -> str:
    """Return canonical SHA-256 hex digest of a JSON-serializable object."""
    return hashlib.sha256(canonical_json(obj).encode("utf-8")).hexdigest()


def text_sha256(text: str) -> str:
    """Return SHA-256 hex digest of UTF-8 text."""
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()


def file_sha256(path: str | Path, chunk_bytes: int) -> str:
    """Return streaming SHA-256 hex digest of a file."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        while True:
            block = handle.read(chunk_bytes)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


@dataclass(frozen=True)
class NodeParameter:
    """Typed parameter axis inside a multi-dimensional configuration settings grid."""

    name: str
    kind: str
    default: Any
    low: float | int | None = None
    high: float | int | None = None
    step: float | int | None = None
    choices: tuple[Any, ...] = ()

    def clamp(self, value: Any) -> Any:
        """Clamp or validate a candidate value onto declared parameter bounds."""
        if self.kind == "boolean":
            return bool(value)
        if self.kind == "choice":
            if value in self.choices:
                return value
            return self.default
        if self.kind == "integer_range":
            val = int(round(float(value)))
            if self.low is not None:
                val = max(int(self.low), val)
            if self.high is not None:
                val = min(int(self.high), val)
            return val
        if self.kind == "float_range":
            val_f = float(value)
            if self.low is not None:
                val_f = max(float(self.low), val_f)
            if self.high is not None:
                val_f = min(float(self.high), val_f)
            return val_f
        raise ValueError(f"Unsupported axis kind '{self.kind}' for '{self.name}'.")

    def is_at_boundary(self, value: Any) -> str | None:
        """Report whether a numeric value saturates the low or high axis boundary."""
        if self.kind not in ("integer_range", "float_range"):
            return None
        num = float(value)
        if self.low is not None and num <= float(self.low):
            return "low"
        if self.high is not None and num >= float(self.high):
            return "high"
        return None


@dataclass(frozen=True)
class GridCell:
    """Immutable validated configuration cell resolved from a NodeGrid."""

    cell_id: str
    regime_name: str
    generation: int
    values: dict[str, Any]
    cell_sha256: str

    def get_int(self, key: str) -> int:
        """Read a typed integer axis value."""
        return int(self.values[key])

    def get_float(self, key: str) -> float:
        """Read a typed float axis value."""
        return float(self.values[key])

    def get_bool(self, key: str) -> bool:
        """Read a typed boolean axis value."""
        return bool(self.values[key])

    def get_str(self, key: str) -> str:
        """Read a typed string axis value."""
        return str(self.values[key])

    def to_dict(self) -> dict[str, Any]:
        """Serialize grid cell for receipts."""
        return {
            "cell_id": self.cell_id,
            "regime_name": self.regime_name,
            "generation": self.generation,
            "values": dict(self.values),
            "cell_sha256": self.cell_sha256,
        }


class ParameterBounds:
    """Runtime clamping and cross-parameter constraint validator."""

    def __init__(
        self,
        axes: dict[str, NodeParameter],
        constraints: Sequence[dict[str, Any]],
    ) -> None:
        self._axes = dict(axes)
        self._constraints = list(constraints)

    def clamp_values(self, raw_values: dict[str, Any]) -> dict[str, Any]:
        """Clamp every axis value to declared parameter bounds."""
        resolved: dict[str, Any] = {}
        for name, param in self._axes.items():
            candidate = raw_values.get(name, param.default)
            resolved[name] = param.clamp(candidate)
        return resolved

    def validate_constraints(self, values: dict[str, Any]) -> None:
        """Fail closed if any declared cross-parameter inequality fails."""
        for rule in self._constraints:
            lhs_val = float(values[rule["lhs"]])
            rhs_val = float(values[rule["rhs"]])
            op = str(rule["op"])
            ok = False
            if op == ">":
                ok = lhs_val > rhs_val
            elif op == ">=":
                ok = lhs_val >= rhs_val
            elif op == "<":
                ok = lhs_val < rhs_val
            elif op == "<=":
                ok = lhs_val <= rhs_val
            elif op == "==":
                ok = lhs_val == rhs_val
            else:
                raise ValueError(f"Unsupported constraint operator: {op}")
            if not ok:
                raise ValueError(
                    f"Constraint violation: {rule['lhs']} ({lhs_val}) {op} {rule['rhs']} ({rhs_val}). {rule.get('reason', '')}"
                )


class GridLedger:
    """Tracks every configuration cell lifecycle and enforces verified-only promotion."""

    VALID_STAGES = (
        "represented",
        "applicable",
        "proposed",
        "dispatched",
        "evaluated",
        "verified",
        "promoted",
    )

    def __init__(self) -> None:
        self._entries: dict[str, dict[str, Any]] = {}
        self._history: list[dict[str, Any]] = []

    def register_cell(self, cell: GridCell) -> None:
        """Register a grid cell in the initial represented stage."""
        self._entries[cell.cell_id] = {
            "cell_id": cell.cell_id,
            "regime_name": cell.regime_name,
            "generation": cell.generation,
            "stage": self.VALID_STAGES[0],
            "values": dict(cell.values),
            "cell_sha256": cell.cell_sha256,
            "evidence": {},
            "updated_at_utc": utc_now_iso(),
        }
        self._history.append(
            {
                "cell_id": cell.cell_id,
                "stage": self.VALID_STAGES[0],
                "timestamp_utc": utc_now_iso(),
            }
        )

    def transition(
        self,
        cell_id: str,
        next_stage: str,
        evidence: dict[str, Any] | None = None,
    ) -> None:
        """Advance a cell along the strict lifecycle order without skipping."""
        if cell_id not in self._entries:
            raise KeyError(f"Unknown grid cell '{cell_id}'.")
        if next_stage not in self.VALID_STAGES:
            raise ValueError(f"Unknown lifecycle stage '{next_stage}'.")
        entry = self._entries[cell_id]
        current_idx = self.VALID_STAGES.index(entry["stage"])
        target_idx = self.VALID_STAGES.index(next_stage)
        if target_idx != current_idx + 1:
            raise ValueError(
                f"Invalid lifecycle jump for '{cell_id}': {entry['stage']} -> {next_stage}"
            )
        if next_stage == "promoted" and entry["stage"] != "verified":
            raise ValueError("Cannot promote an unverified configuration cell.")
        entry["stage"] = next_stage
        entry["updated_at_utc"] = utc_now_iso()
        if evidence:
            entry["evidence"].update(evidence)
        self._history.append(
            {
                "cell_id": cell_id,
                "stage": next_stage,
                "timestamp_utc": utc_now_iso(),
            }
        )

    def advance_to(
        self,
        cell_id: str,
        target_stage: str,
        evidence: dict[str, Any] | None = None,
    ) -> None:
        """Advance sequentially up to target_stage, attaching evidence on final step."""
        entry = self._entries[cell_id]
        cur_idx = self.VALID_STAGES.index(entry["stage"])
        tgt_idx = self.VALID_STAGES.index(target_stage)
        if tgt_idx < cur_idx:
            raise ValueError(f"Cannot regress cell '{cell_id}' from {entry['stage']} to {target_stage}.")
        for idx in range(cur_idx + 1, tgt_idx + 1):
            step_ev = evidence if idx == tgt_idx else None
            self.transition(cell_id, self.VALID_STAGES[idx], evidence=step_ev)

    def get_entry(self, cell_id: str) -> dict[str, Any]:
        """Return a shallow copy of a ledger entry."""
        return dict(self._entries[cell_id])

    def snapshot(self) -> dict[str, Any]:
        """Export the complete ledger state for receipt persistence."""
        return {
            "entries": dict(self._entries),
            "history": list(self._history),
        }


class OperationCostLedger:
    """Tracks measured execution cost and token usage against the configured budget cap."""

    def __init__(self, budget_cap_usd: float) -> None:
        self._budget_cap_usd = float(budget_cap_usd)
        self._records: list[dict[str, Any]] = []
        self._total_usd = 0.0

    def record(
        self,
        operation_id: str,
        model_slug: str,
        prompt_tokens: int,
        completion_tokens: int,
        cost_usd: float,
        latency_seconds: float,
    ) -> None:
        """Record a measured operation cost entry."""
        self._total_usd += float(cost_usd)
        self._records.append(
            {
                "operation_id": operation_id,
                "model_slug": model_slug,
                "prompt_tokens": int(prompt_tokens),
                "completion_tokens": int(completion_tokens),
                "cost_usd": float(cost_usd),
                "latency_seconds": float(latency_seconds),
                "recorded_at_utc": utc_now_iso(),
            }
        )

    @property
    def total_usd(self) -> float:
        """Return cumulative measured spend in USD."""
        return self._total_usd

    @property
    def remaining_usd(self) -> float:
        """Return remaining budget headroom in USD."""
        return max(0.0, self._budget_cap_usd - self._total_usd)

    def check_budget_or_raise(self, additional_usd: float = 0.0) -> None:
        """Fail closed if cumulative spend exceeds the configured budget cap."""
        if self._total_usd + float(additional_usd) > self._budget_cap_usd:
            raise RuntimeError(
                f"Budget cap exceeded: {self._total_usd + float(additional_usd):.6f} > {self._budget_cap_usd:.6f}"
            )

    def summary(self) -> dict[str, Any]:
        """Export aggregated cost telemetry."""
        return {
            "budget_cap_usd": self._budget_cap_usd,
            "total_usd": self._total_usd,
            "remaining_usd": self.remaining_usd,
            "operation_count": len(self._records),
            "total_prompt_tokens": sum(r["prompt_tokens"] for r in self._records),
            "total_completion_tokens": sum(r["completion_tokens"] for r in self._records),
        }


class NodeGrid:
    """Declarative multi-dimensional settings grid with contextual regime lookup and boundary auto-expansion."""

    def __init__(self, payload: dict[str, Any]) -> None:
        self._raw = json.loads(json.dumps(payload))
        self.schema_id = str(payload["schema_id"])
        self.grid_version = str(payload["grid_version"])
        self.generation = int(payload["generation"])
        self.axes: dict[str, NodeParameter] = {}
        for name, spec in payload["axes"].items():
            self.axes[name] = NodeParameter(
                name=name,
                kind=str(spec["kind"]),
                default=spec["default"],
                low=spec.get("low"),
                high=spec.get("high"),
                step=spec.get("step"),
                choices=tuple(spec.get("choices", ())),
            )
        self.constraints = list(payload.get("constraints", []))
        self.bounds = ParameterBounds(self.axes, self.constraints)
        self.regimes = dict(payload.get("regimes", {}))
        self.expansion_policy = dict(payload.get("boundary_expansion_policy", {}))

    @classmethod
    def from_file(cls, path: str | Path) -> "NodeGrid":
        """Load a NodeGrid specification from a declarative JSON file."""
        return cls(json.loads(Path(path).read_text(encoding="utf-8")))

    @property
    def raw(self) -> dict[str, Any]:
        """Return underlying declarative payload dictionary."""
        return self._raw

    def section(self, name: str) -> dict[str, Any]:
        """Return a named configuration section dictionary."""
        return dict(self._raw[name])

    def resolve_cell(
        self,
        regime_name: str,
        overrides: dict[str, Any] | None = None,
        cell_id: str | None = None,
    ) -> GridCell:
        """Resolve, clamp, and validate a contextual regime configuration cell."""
        if regime_name not in self.regimes:
            raise KeyError(f"Unknown regime '{regime_name}'.")
        merged: dict[str, Any] = {name: p.default for name, p in self.axes.items()}
        merged.update(self.regimes[regime_name])
        if overrides:
            merged.update(overrides)
        clamped = self.bounds.clamp_values(merged)
        self.bounds.validate_constraints(clamped)
        digest = canonical_sha256(clamped)
        cid = cell_id or f"{regime_name}_g{self.generation}"
        return GridCell(
            cell_id=cid,
            regime_name=regime_name,
            generation=self.generation,
            values=clamped,
            cell_sha256=digest,
        )

    def expand_axis_boundary(
        self,
        axis_name: str,
        direction: str = "high",
    ) -> "NodeGrid":
        """Spawn a new NodeGrid generation with an expanded boundary on a saturated axis."""
        expandable = set(self.expansion_policy.get("expandable_axes", []))
        if axis_name not in expandable:
            raise ValueError(f"Axis '{axis_name}' is not declared expandable.")
        if axis_name not in self.axes:
            raise KeyError(f"Unknown axis '{axis_name}'.")

        new_payload = json.loads(json.dumps(self._raw))
        new_payload["generation"] = self.generation + 1
        axis_spec = new_payload["axes"][axis_name]
        param = self.axes[axis_name]
        growth = float(self.expansion_policy["growth_factor"])
        step_mult = int(self.expansion_policy["integer_step_multiplier"])

        if param.kind == "integer_range":
            step_val = int(param.step) if param.step is not None else 1
            delta = step_val * step_mult
            if direction == "high" and param.high is not None:
                axis_spec["high"] = int(param.high) + delta
            elif direction == "low" and param.low is not None:
                axis_spec["low"] = max(0, int(param.low) - delta)
            else:
                raise ValueError(f"Invalid expansion direction '{direction}'.")
        elif param.kind == "float_range":
            if direction == "high" and param.high is not None:
                axis_spec["high"] = float(param.high) * growth
            elif direction == "low" and param.low is not None:
                axis_spec["low"] = float(param.low) / growth
            else:
                raise ValueError(f"Invalid expansion direction '{direction}'.")
        else:
            raise ValueError(f"Axis '{axis_name}' of kind '{param.kind}' cannot expand numerically.")

        return NodeGrid(new_payload)
