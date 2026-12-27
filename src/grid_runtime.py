"""Grid-governed runtime primitives: NodeGrid, GridCell, GridLedger, ParameterBounds, statistics, and hashing."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import random
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ParameterBounds:
    """Declarative axis specification supporting choice, integer_range, float_range, and boolean."""

    name: str
    kind: str
    default: Any
    low: float | int | None = None
    high: float | int | None = None
    step: float | int | None = None
    choices: tuple[Any, ...] = ()

    def clamp_or_validate(self, value: Any) -> Any:
        if self.kind == "boolean":
            if not isinstance(value, bool):
                raise ValueError(f"Parameter {self.name} requires bool, got {type(value).__name__}")
            return value
        if self.kind == "choice":
            if value not in self.choices:
                raise ValueError(f"Parameter {self.name}={value!r} not in {self.choices}")
            return value
        if self.kind == "integer_range":
            ival = int(round(float(value)))
            assert self.low is not None and self.high is not None
            if ival < int(self.low):
                return int(self.low)
            if ival > int(self.high):
                return int(self.high)
            return ival
        if self.kind == "float_range":
            fval = float(value)
            assert self.low is not None and self.high is not None
            if fval < float(self.low):
                return float(self.low)
            if fval > float(self.high):
                return float(self.high)
            return fval
        raise ValueError(f"Unsupported parameter kind: {self.kind}")

    def saturated_boundary(self, observed: float | int) -> str | None:
        if self.kind not in ("integer_range", "float_range"):
            return None
        assert self.low is not None and self.high is not None
        if float(observed) >= float(self.high):
            return "high"
        if float(observed) <= float(self.low):
            return "low"
        return None


@dataclass(frozen=True)
class GridCell:
    """Validated cell resolved from a NodeGrid regime."""

    grid_id: str
    generation: int
    regime_name: str
    cell_id: str
    values: dict[str, Any]
    cell_sha256: str

    def get_int(self, key: str) -> int:
        return int(self.values[key])

    def get_float(self, key: str) -> float:
        return float(self.values[key])

    def get_bool(self, key: str) -> bool:
        return bool(self.values[key])

    def get_str(self, key: str) -> str:
        return str(self.values[key])


class NodeGrid:
    """Multi-dimensional declarative configuration settings grid with constraints and auto-expansion."""

    def __init__(self, raw_spec: dict[str, Any]) -> None:
        self.raw_spec = raw_spec
        self.schema_id = str(raw_spec["schema_id"])
        self.schema_version = str(raw_spec.get("schema_version", "1.0.0"))
        self.generation = int(raw_spec["generation"])
        self.default_regime = str(raw_spec["default_regime"])
        self.lifecycle_order = tuple(str(s) for s in raw_spec["lifecycle_order"])
        self.axes: dict[str, ParameterBounds] = {}
        for axis_name, spec in raw_spec["axes"].items():
            self.axes[axis_name] = ParameterBounds(
                name=axis_name,
                kind=str(spec["kind"]),
                default=spec["default"],
                low=spec.get("low"),
                high=spec.get("high"),
                step=spec.get("step"),
                choices=tuple(spec.get("choices", ())),
            )
        self.constraints = list(raw_spec.get("constraints", []))
        self.regimes = dict(raw_spec.get("regimes", {}))
        self.expansion_policy = dict(raw_spec.get("boundary_expansion_policy", {}))

    @classmethod
    def from_json(cls, path: Path) -> "NodeGrid":
        return cls(json.loads(path.read_text(encoding="utf-8")))

    def section(self, name: str) -> dict[str, Any]:
        return dict(self.raw_spec[name])

    def raw_section(self, name: str) -> Any:
        return self.raw_spec[name]

    def digest_sha256(self) -> str:
        return canonical_sha256(self.raw_spec)

    def _check_constraints(self, values: dict[str, Any]) -> None:
        for rule in self.constraints:
            lhs = float(values[rule["lhs"]])
            rhs = float(values[rule["rhs"]])
            op = str(rule["op"])
            ok = False
            if op == ">":
                ok = lhs > rhs
            elif op == ">=":
                ok = lhs >= rhs
            elif op == "<":
                ok = lhs < rhs
            elif op == "<=":
                ok = lhs <= rhs
            elif op == "==":
                ok = lhs == rhs
            if not ok:
                raise ValueError(f"Constraint failed: {rule['id']} ({lhs} {op} {rhs})")

    def resolve_cell(
        self,
        regime_name: str | None = None,
        overrides: dict[str, Any] | None = None,
    ) -> GridCell:
        target = regime_name or self.default_regime
        if target not in self.regimes:
            raise KeyError(f"Unknown regime: {target}")
        regime_spec = dict(self.regimes[target])
        cell_id = str(regime_spec.pop("cell_id", f"cell-g{self.generation}-{target}"))
        merged: dict[str, Any] = {}
        for axis_name, bounds in self.axes.items():
            raw_val = regime_spec.get(axis_name, bounds.default)
            if overrides and axis_name in overrides:
                raw_val = overrides[axis_name]
            merged[axis_name] = bounds.clamp_or_validate(raw_val)
        self._check_constraints(merged)
        cell_hash = canonical_sha256(
            {
                "grid_id": self.schema_id,
                "generation": self.generation,
                "regime_name": target,
                "cell_id": cell_id,
                "values": merged,
            }
        )
        return GridCell(
            grid_id=self.schema_id,
            generation=self.generation,
            regime_name=target,
            cell_id=cell_id,
            values=merged,
            cell_sha256=cell_hash,
        )

    def expand_boundary(self, axis_name: str, observed_value: float | int) -> "NodeGrid":
        """Create a next-generation NodeGrid when empirical values saturate an axis ceiling/floor."""
        if axis_name not in self.axes:
            raise KeyError(f"Unknown axis for expansion: {axis_name}")
        bounds = self.axes[axis_name]
        side = bounds.saturated_boundary(observed_value)
        if side is None:
            return self
        cloned = json.loads(json.dumps(self.raw_spec))
        cloned["generation"] = self.generation + 1
        axis_spec = cloned["axes"][axis_name]
        mult = float(self.expansion_policy["expansion_step_multiplier"])
        margin_ratio = float(self.expansion_policy["float_margin_ratio"])
        span = float(axis_spec["high"]) - float(axis_spec["low"])
        if bounds.kind == "integer_range":
            delta = max(1, int(round(span * margin_ratio * mult)))
            if side == "high":
                axis_spec["high"] = int(axis_spec["high"]) + delta
            else:
                axis_spec["low"] = max(0, int(axis_spec["low"]) - delta)
        else:
            delta_f = max(float(axis_spec.get("step", 1.0)), span * margin_ratio * mult)
            if side == "high":
                axis_spec["high"] = float(axis_spec["high"]) + delta_f
            else:
                axis_spec["low"] = float(axis_spec["low"]) - delta_f
        return NodeGrid(cloned)


@dataclass
class GridLedger:
    """Tracks monotonic lifecycle progression for evaluated NodeGrid cells."""

    lifecycle_order: tuple[str, ...]
    transitions: list[dict[str, Any]] = field(default_factory=list)
    current_state: dict[str, str] = field(default_factory=dict)

    def record(
        self,
        cell: GridCell,
        target_state: str,
        evidence_note: str,
        evidence_sha256: str = "",
    ) -> None:
        if target_state not in self.lifecycle_order:
            raise ValueError(f"Invalid lifecycle state: {target_state}")
        prev = self.current_state.get(cell.cell_id)
        if prev is not None:
            prev_idx = self.lifecycle_order.index(prev)
            next_idx = self.lifecycle_order.index(target_state)
            if next_idx != prev_idx + 1:
                raise ValueError(
                    f"Illegal lifecycle transition for {cell.cell_id}: {prev} -> {target_state}"
                )
        else:
            if self.lifecycle_order.index(target_state) != 0:
                raise ValueError(f"Initial state must be {self.lifecycle_order[0]}, got {target_state}")
        self.current_state[cell.cell_id] = target_state
        self.transitions.append(
            {
                "timestamp_utc": utc_now_iso(),
                "cell_id": cell.cell_id,
                "cell_sha256": cell.cell_sha256,
                "generation": cell.generation,
                "state": target_state,
                "evidence_note": evidence_note,
                "evidence_sha256": evidence_sha256,
            }
        )

    def snapshot(self) -> dict[str, Any]:
        return {
            "states": dict(self.current_state),
            "transition_count": len(self.transitions),
            "transitions": list(self.transitions),
        }


@dataclass
class OperationCostLedger:
    """Records empirical execution duration, call counts, and USD spend per operation."""

    entries: list[dict[str, Any]] = field(default_factory=list)

    def log(
        self,
        operation: str,
        regime: str,
        duration_sec: float,
        spend_usd: float,
        item_count: int,
        decimal_places: int,
        cost_decimal_places: int,
    ) -> None:
        self.entries.append(
            {
                "timestamp_utc": utc_now_iso(),
                "operation": operation,
                "regime": regime,
                "duration_sec": round(float(duration_sec), decimal_places),
                "spend_usd": round(float(spend_usd), cost_decimal_places),
                "item_count": int(item_count),
            }
        )

    def summary(self, decimal_places: int, cost_decimal_places: int) -> dict[str, Any]:
        total_dur = sum(float(e["duration_sec"]) for e in self.entries)
        total_usd = sum(float(e["spend_usd"]) for e in self.entries)
        total_items = sum(int(e["item_count"]) for e in self.entries)
        return {
            "operation_count": len(self.entries),
            "total_duration_sec": round(total_dur, decimal_places),
            "total_spend_usd": round(total_usd, cost_decimal_places),
            "total_items": total_items,
            "entries": list(self.entries),
        }


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def canonical_sha256(payload: Any) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode(
        "utf-8"
    )
    return hashlib.sha256(encoded).hexdigest()


def file_sha256(path: Path, chunk_bytes: int) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(chunk_bytes)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def confidence_band_label(score: float, math_cfg: dict[str, Any]) -> str:
    if score >= float(math_cfg["strong_usable_cutoff"]):
        return "strong_usable"
    if score >= float(math_cfg["usable_cutoff"]):
        return "usable"
    if score >= float(math_cfg["borderline_cutoff"]):
        return "borderline_below_usable"
    return "weak_below_usable"


def wilson_interval_95(successes: int, total: int, math_cfg: dict[str, Any]) -> dict[str, Any]:
    """Compute Wilson 95% binomial confidence interval using grid-injected constants."""
    dec = int(math_cfg["decimal_places"])
    pct_scale = float(math_cfg["percent_scale"])
    if total <= 0:
        return {
            "k": 0,
            "n": 0,
            "rate_pct": 0.0,
            "ci95_lo_pct": 0.0,
            "ci95_hi_pct": 0.0,
            "band": "weak_below_usable",
        }
    z = float(math_cfg["wilson_z_95"])
    half_div = float(math_cfg["half_divisor"])
    quad_fac = float(math_cfg["quadratic_factor"])
    p = float(successes) / float(total)
    z2 = z * z
    denom = 1.0 + z2 / float(total)
    center = (p + z2 / (half_div * float(total))) / denom
    rad = (
        z * math.sqrt((p * (1.0 - p) + z2 / (quad_fac * float(total))) / float(total))
    ) / denom
    lo = max(0.0, center - rad) * pct_scale
    hi = min(1.0, center + rad) * pct_scale
    rate = p * pct_scale
    return {
        "k": int(successes),
        "n": int(total),
        "rate_pct": round(rate, dec),
        "ci95_lo_pct": round(lo, dec),
        "ci95_hi_pct": round(hi, dec),
        "band": confidence_band_label(rate, math_cfg),
    }


def bootstrap_mean_ci_95(
    values: list[float],
    resamples: int,
    math_cfg: dict[str, Any],
) -> dict[str, Any]:
    """Compute deterministic percentile bootstrap 95% CI using grid-injected constants."""
    dec = int(math_cfg["decimal_places"])
    n = len(values)
    if n == 0:
        return {
            "n": 0,
            "mean": 0.0,
            "ci95_lo": 0.0,
            "ci95_hi": 0.0,
            "resamples": int(resamples),
            "band": "weak_below_usable",
        }
    mean_val = sum(values) / float(n)
    rng = random.Random(int(math_cfg["bootstrap_seed"]))
    means: list[float] = []
    for _ in range(int(resamples)):
        sample_sum = 0.0
        for _ in range(n):
            sample_sum += values[rng.randrange(n)]
        means.append(sample_sum / float(n))
    means.sort()
    lo_idx = max(0, min(len(means) - 1, int(float(math_cfg["ci_lower_quantile"]) * len(means))))
    hi_idx = max(0, min(len(means) - 1, int(float(math_cfg["ci_upper_quantile"]) * len(means))))
    return {
        "n": n,
        "mean": round(mean_val, dec),
        "ci95_lo": round(means[lo_idx], dec),
        "ci95_hi": round(means[hi_idx], dec),
        "resamples": int(resamples),
        "band": confidence_band_label(mean_val, math_cfg),
    }
