"""Deterministic Wilson 95% CI, seeded bootstrap 95% CI, and analog band analytics."""

from __future__ import annotations

import math
import random
from typing import Any, Sequence

from .scorer_grid_runtime import GridCell, NodeGrid


class StatisticalEvaluator:
    """Grid-governed deterministic statistics engine for proportions, means, and paired lifts."""

    def __init__(self, grid: NodeGrid, cell: GridCell) -> None:
        self._grid = grid
        self._cell = cell
        rt = grid.section("runtime_constants")
        self._scale = float(rt["percent_scale"])
        self._half = float(rt["wilson_half_factor"])
        self._quarter = float(rt["wilson_quarter_factor"])
        self._f1_factor = float(rt["f1_harmonic_factor"])
        self._round_score = int(rt["round_score_digits"])
        self._round_pct = int(rt["round_pct_digits"])
        self._round_ratio = int(rt["round_ratio_digits"])
        self._z = cell.get_float("wilson_z_score")
        self._resamples = cell.get_int("bootstrap_resamples")
        self._seed = cell.get_int("bootstrap_seed")
        self._alpha = cell.get_float("ci_alpha")

    def classify_band(self, score: float) -> str:
        """Map a continuous 0 to 100 score onto its declared analog confidence band."""
        for band in self._grid.raw["analog_bands"]:
            min_axis = band["min_axis"]
            if min_axis is None:
                return str(band["label"])
            if float(score) >= self._cell.get_float(str(min_axis)):
                return str(band["label"])
        return str(self._grid.raw["analog_bands"][-1]["label"])

    def wilson_ci(self, successes: int, total: int) -> dict[str, Any]:
        """Compute exact two-sided Wilson score 95% CI on a binomial proportion."""
        if total <= 0:
            return {
                "k": 0,
                "n": 0,
                "rate_pct": 0.0,
                "ci_low_pct": 0.0,
                "ci_high_pct": 0.0,
            }
        k = max(0, min(int(successes), int(total)))
        n = int(total)
        p_hat = float(k) / float(n)
        z_sq = self._z * self._z
        denom = 1.0 + z_sq / float(n)
        center = (p_hat + z_sq / (self._half * float(n))) / denom
        margin = (
            self._z
            * math.sqrt(
                (p_hat * (1.0 - p_hat) + z_sq / (self._quarter * float(n))) / float(n)
            )
            / denom
        )
        lo = max(0.0, center - margin) * self._scale
        hi = min(1.0, center + margin) * self._scale
        return {
            "k": k,
            "n": n,
            "rate_pct": round(p_hat * self._scale, self._round_pct),
            "ci_low_pct": round(lo, self._round_pct),
            "ci_high_pct": round(hi, self._round_pct),
        }

    def bootstrap_mean_ci(
        self,
        values: Sequence[float],
        seed_offset: int = 0,
    ) -> dict[str, Any]:
        """Compute deterministic percentile bootstrap 95% CI for a continuous mean."""
        vals = [float(v) for v in values]
        n = len(vals)
        if n == 0:
            return {
                "n": 0,
                "mean": 0.0,
                "ci_low": 0.0,
                "ci_high": 0.0,
                "resamples": self._resamples,
            }
        mean_val = sum(vals) / float(n)
        if n == 1:
            r = round(mean_val, self._round_score)
            return {
                "n": 1,
                "mean": r,
                "ci_low": r,
                "ci_high": r,
                "resamples": self._resamples,
            }
        rng = random.Random(self._seed + int(seed_offset))
        boot_means: list[float] = []
        inv_n = 1.0 / float(n)
        for _ in range(self._resamples):
            acc = 0.0
            for _ in range(n):
                acc += vals[rng.randrange(n)]
            boot_means.append(acc * inv_n)
        boot_means.sort()
        lo_idx = max(0, int(math.floor((self._alpha / self._half) * float(self._resamples))))
        hi_idx = min(
            self._resamples - 1,
            int(math.ceil((1.0 - self._alpha / self._half) * float(self._resamples))) - 1,
        )
        return {
            "n": n,
            "mean": round(mean_val, self._round_score),
            "ci_low": round(boot_means[lo_idx], self._round_score),
            "ci_high": round(boot_means[hi_idx], self._round_score),
            "resamples": self._resamples,
        }

    def bootstrap_paired_lift_ci(
        self,
        treatment: Sequence[float],
        baseline: Sequence[float],
        seed_offset: int = 0,
    ) -> dict[str, Any]:
        """Compute deterministic paired bootstrap 95% CI for (treatment - baseline)."""
        if len(treatment) != len(baseline):
            raise ValueError("Paired bootstrap inputs must have identical lengths.")
        diffs = [float(t) - float(b) for t, b in zip(treatment, baseline)]
        return self.bootstrap_mean_ci(diffs, seed_offset=seed_offset)

    def _f1_from_pairs(self, pairs: Sequence[tuple[bool, bool]]) -> float:
        tp = sum(1 for gold, pred in pairs if gold and pred)
        fp = sum(1 for gold, pred in pairs if (not gold) and pred)
        fn = sum(1 for gold, pred in pairs if gold and (not pred))
        denom = self._f1_factor * float(tp) + float(fp) + float(fn)
        if denom <= 0.0:
            return 0.0
        return (self._f1_factor * float(tp)) / denom

    def binary_classification_metrics(
        self,
        gold_labels: Sequence[bool],
        pred_labels: Sequence[bool],
        seed_offset: int = 0,
    ) -> dict[str, Any]:
        """Compute exact confusion counts, Wilson 95% CIs on rates, and bootstrap 95% CI on F1."""
        if len(gold_labels) != len(pred_labels):
            raise ValueError("Gold and predicted label sequences must have equal length.")
        pairs = [(bool(g), bool(p)) for g, p in zip(gold_labels, pred_labels)]
        n = len(pairs)
        tp = sum(1 for g, p in pairs if g and p)
        fp = sum(1 for g, p in pairs if (not g) and p)
        tn = sum(1 for g, p in pairs if (not g) and (not p))
        fn = sum(1 for g, p in pairs if g and (not p))

        precision = self.wilson_ci(tp, tp + fp)
        recall = self.wilson_ci(tp, tp + fn)
        fpr = self.wilson_ci(fp, fp + tn)
        fnr = self.wilson_ci(fn, fn + tp)
        accuracy = self.wilson_ci(tp + tn, n)
        f1_point = self._f1_from_pairs(pairs)

        rng = random.Random(self._seed + int(seed_offset))
        boot_f1: list[float] = []
        for _ in range(self._resamples):
            sample = [pairs[rng.randrange(n)] for _ in range(n)] if n > 0 else []
            boot_f1.append(self._f1_from_pairs(sample))
        boot_f1.sort()
        lo_idx = max(0, int(math.floor((self._alpha / self._half) * float(self._resamples))))
        hi_idx = min(
            self._resamples - 1,
            int(math.ceil((1.0 - self._alpha / self._half) * float(self._resamples))) - 1,
        )
        return {
            "n": n,
            "tp": tp,
            "fp": fp,
            "tn": tn,
            "fn": fn,
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "fpr": fpr,
            "fnr": fnr,
            "f1": {
                "value": round(f1_point, self._round_ratio),
                "ci_low": round(boot_f1[lo_idx], self._round_ratio),
                "ci_high": round(boot_f1[hi_idx], self._round_ratio),
                "pct": round(f1_point * self._scale, self._round_pct),
                "ci_low_pct": round(boot_f1[lo_idx] * self._scale, self._round_pct),
                "ci_high_pct": round(boot_f1[hi_idx] * self._scale, self._round_pct),
            },
        }

    def bootstrap_paired_f1_lift(
        self,
        gold_labels: Sequence[bool],
        pred_new: Sequence[bool],
        pred_old: Sequence[bool],
        seed_offset: int = 0,
    ) -> dict[str, Any]:
        """Compute deterministic paired bootstrap 95% CI on F1(new) - F1(old) and FPR(old) - FPR(new)."""
        n = len(gold_labels)
        triples = [
            (bool(g), bool(pn), bool(po))
            for g, pn, po in zip(gold_labels, pred_new, pred_old)
        ]
        f1_new = self._f1_from_pairs([(g, pn) for g, pn, _ in triples])
        f1_old = self._f1_from_pairs([(g, po) for g, _, po in triples])
        point_f1_lift = f1_new - f1_old

        neg_total = sum(1 for g, _, _ in triples if not g)
        fp_new = sum(1 for g, pn, _ in triples if (not g) and pn)
        fp_old = sum(1 for g, _, po in triples if (not g) and po)
        fpr_drop_pct = (
            ((float(fp_old) - float(fp_new)) / float(neg_total)) * self._scale
            if neg_total > 0
            else 0.0
        )

        rng = random.Random(self._seed + int(seed_offset))
        boot_lifts: list[float] = []
        boot_fpr_drops: list[float] = []
        for _ in range(self._resamples):
            samp = [triples[rng.randrange(n)] for _ in range(n)] if n > 0 else []
            fn_s = self._f1_from_pairs([(g, pn) for g, pn, _ in samp])
            fo_s = self._f1_from_pairs([(g, po) for g, _, po in samp])
            boot_lifts.append(fn_s - fo_s)
            neg_s = sum(1 for g, _, _ in samp if not g)
            if neg_s > 0:
                fpn_s = sum(1 for g, pn, _ in samp if (not g) and pn)
                fpo_s = sum(1 for g, _, po in samp if (not g) and po)
                boot_fpr_drops.append(((float(fpo_s) - float(fpn_s)) / float(neg_s)) * self._scale)
            else:
                boot_fpr_drops.append(0.0)
        boot_lifts.sort()
        boot_fpr_drops.sort()
        lo_idx = max(0, int(math.floor((self._alpha / self._half) * float(self._resamples))))
        hi_idx = min(
            self._resamples - 1,
            int(math.ceil((1.0 - self._alpha / self._half) * float(self._resamples))) - 1,
        )
        return {
            "f1_lift": round(point_f1_lift, self._round_ratio),
            "f1_lift_ci_low": round(boot_lifts[lo_idx], self._round_ratio),
            "f1_lift_ci_high": round(boot_lifts[hi_idx], self._round_ratio),
            "f1_lift_pct_pts": round(point_f1_lift * self._scale, self._round_pct),
            "f1_lift_pct_pts_ci_low": round(boot_lifts[lo_idx] * self._scale, self._round_pct),
            "f1_lift_pct_pts_ci_high": round(boot_lifts[hi_idx] * self._scale, self._round_pct),
            "fpr_drop_pct_pts": round(fpr_drop_pct, self._round_pct),
            "fpr_drop_ci_low": round(boot_fpr_drops[lo_idx], self._round_pct),
            "fpr_drop_ci_high": round(boot_fpr_drops[hi_idx], self._round_pct),
        }
