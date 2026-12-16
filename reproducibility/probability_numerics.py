"""Bernoulli arithmetic with outward bounds, Python 3.10+ and stdlib only.

The examples test numerical calculations; their parameters are not physical
estimates for the origin of life.

Decimal.ln/exp are correctly rounded according to the Python documentation:
https://docs.python.org/3/library/decimal.html

Adaptive precision retains the exact finite decimal 1-p. Directed bounds on
logarithms certify the integer threshold at N-1 and N. This is stronger than
merely repeating the same rounded calculation. Exact rational arithmetic handles
small equality cases (e.g. p=.5 and target=.75), where logarithm intervals overlap
at every precision. Resource limits raise an error instead of guessing.
"""

from __future__ import annotations

from decimal import (
    Decimal, Inexact, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN,
    Underflow, localcontext,
)
from fractions import Fraction
from hashlib import sha256
import json
from math import ceil, log, log1p
from pathlib import Path


ONE = Decimal(1)
ZERO = Decimal(0)


def _probability(value, name):
    if isinstance(value, bool) or not isinstance(value, (str, int, Decimal)):
        raise TypeError(name + " must be a decimal string, Decimal or integer; floats are not exact inputs")
    try:
        value = Decimal(value)
    except Exception as exc:
        raise ValueError(name + " must be a finite decimal in (0,1)") from exc
    if not value.is_finite() or not ZERO < value < ONE:
        raise ValueError(name + " must be a finite decimal in (0,1)")
    return value


def _precision(values, digits, guard_digits, max_precision):
    for label, item, minimum in (("digits", digits, 10), ("guard_digits", guard_digits, 10),
                                 ("max_precision", max_precision, 20)):
        if isinstance(item, bool) or not isinstance(item, int) or item < minimum:
            raise ValueError(label + " is outside its supported range")
    # Number of fractional places is sufficient to subtract every finite decimal
    # input from 1 exactly. The magnitude term additionally leaves useful digits
    # after cancelling exp(x) from 1 when success is extremely small.
    required = max(
        digits + guard_digits,
        *(max(0, -value.adjusted()) + digits + guard_digits for value in values),
        *(max(len(value.as_tuple().digits), -value.as_tuple().exponent) + guard_digits
          for value in values),
    )
    if required > max_precision:
        raise ValueError("Requested inputs exceed max_precision; increase it explicitly")
    return required


def _log_bounds_of_complement(value, ctx):
    ctx.clear_flags()
    complement = ONE - value
    if ctx.flags[Inexact] or complement <= ZERO:
        raise ArithmeticError("Working precision did not preserve the exact complement")
    middle = complement.ln()
    # One adjacent representable number on either side encloses a correctly
    # rounded logarithm, including the half-ulp worst case.
    return middle, middle.next_minus(), middle.next_plus()


def _probability_at(n, log_middle, log_lower, log_upper, ctx):
    if n == 0:
        return {"success": ZERO, "failure": ONE, "log_failure": ZERO,
                "success_lower": ZERO, "success_upper": ZERO,
                "log_failure_lower": ZERO, "log_failure_upper": ZERO,
                "failure_underflow": False}
    integer = Decimal(n)
    down, up = ctx.copy(), ctx.copy()
    down.rounding, up.rounding = ROUND_FLOOR, ROUND_CEILING
    log_failure = integer * log_middle
    low = down.multiply(integer, log_lower)
    high = up.multiply(integer, log_upper)
    ctx.clear_flags()
    failure = log_failure.exp()
    underflow = ctx.flags[Underflow] or failure == ZERO
    failure_lower = low.exp().next_minus()
    failure_upper = high.exp().next_plus()
    success_lower = max(ZERO, down.subtract(ONE, failure_upper))
    success_upper = min(ONE, up.subtract(ONE, failure_lower))
    return {
        "success": ONE - failure, "failure": failure, "log_failure": log_failure,
        "success_lower": success_lower, "success_upper": success_upper,
        "log_failure_lower": low, "log_failure_upper": high,
        "failure_underflow": bool(underflow),
    }


def bernoulli_probability(p, n, *, digits=80, guard_digits=30, max_precision=20000):
    """Return 1-(1-p)**n with adaptive precision and outward error bounds.

    n is a nonnegative integer, and p is an exact finite decimal in (0,1).
    Results retain the working precision, so small residuals remain visible.
    If exp underflows at a huge n, failure_underflow is explicit and the finite
    log_failure is still returned: a rounded zero is not a mathematical zero.
    """
    p = _probability(p, "p")
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    precision = _precision((p,), digits, guard_digits, max_precision)
    with localcontext() as ctx:
        ctx.prec, ctx.rounding = precision, ROUND_HALF_EVEN
        logs = _log_bounds_of_complement(p, ctx)
        result = _probability_at(n, *logs, ctx)
        result.update(p=p, N=n, working_precision=precision)
        return result


def _exact_boundary_check(p, target, n, work_limit=100000):
    # Bound exact power work before constructing large rational integers.
    scale = max(len(p.as_tuple().digits), -p.as_tuple().exponent, 1)
    if n < 1 or n > 10000 or n * scale > work_limit:
        return None
    q, s = 1 - Fraction(p), 1 - Fraction(target)
    for candidate in (n, n - 1, n + 1):
        if candidate >= 1 and q ** (candidate - 1) > s >= q ** candidate:
            return candidate
    return None


def bernoulli_threshold(p, target="0.99", *, digits=80, guard_digits=30,
                        max_precision=20000, max_refinements=8):
    """Certify the least integer N with 1-(1-p)**N >= target.

    A certificate compares outward-rounded log-survival intervals at N-1,N
    with the target log-survival interval. It does not depend on subtracting
    almost equal displayed probabilities. Small exact-boundary cases use
    Fraction; unsupported unresolved boundaries raise ArithmeticError.
    """
    p, target = _probability(p, "p"), _probability(target, "target")
    if isinstance(max_refinements, bool) or not isinstance(max_refinements, int) or max_refinements < 1:
        raise ValueError("max_refinements must be a positive integer")
    precision = _precision((p, target), digits, guard_digits, max_precision)
    for attempt in range(max_refinements):
        with localcontext() as ctx:
            ctx.prec, ctx.rounding = precision, ROUND_HALF_EVEN
            log_p, lower_p, upper_p = _log_bounds_of_complement(p, ctx)
            log_target, lower_target, upper_target = _log_bounds_of_complement(target, ctx)
            n = int((log_target / log_p).to_integral_value(rounding=ROUND_CEILING))
            before = _probability_at(n - 1, log_p, lower_p, upper_p, ctx)
            at = _probability_at(n, log_p, lower_p, upper_p, ctx)
            certificate = (before["log_failure_lower"] > upper_target
                           and at["log_failure_upper"] <= lower_target)
            method = "outward_log_intervals"
            if not certificate:
                exact_n = _exact_boundary_check(p, target, n)
                if exact_n is not None:
                    n = exact_n
                    before = _probability_at(n - 1, log_p, lower_p, upper_p, ctx)
                    at = _probability_at(n, log_p, lower_p, upper_p, ctx)
                    certificate, method = True, "exact_rational_boundary"
            if certificate:
                return {
                    "p": p, "target": target, "minimal_N": n,
                    "working_precision": precision, "refinements": attempt,
                    "certified": True, "certificate_method": method,
                    "target_log_failure_lower": lower_target,
                    "target_log_failure_upper": upper_target,
                    "at_N_minus_1": before, "at_N": at,
                }
        new_precision = max(precision + guard_digits, precision * 2)
        if new_precision > max_precision:
            break
        precision = new_precision
    raise ArithmeticError("Integer threshold could not be certified within the precision/work limits")


def _jsonable(value):
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, dict):
        return {key: _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    return value


def numeric_stability_checks():
    """Run bounded reproducible checks and return a JSON-serializable report."""
    records = []
    for exponent in (10, 100, 500):
        p = Decimal("1e-" + str(exponent))
        threshold = bernoulli_threshold(p)
        n = threshold["minimal_N"]
        stronger = bernoulli_threshold(p, digits=120, guard_digits=50)
        assert stronger["minimal_N"] == n
        assert threshold["at_N_minus_1"]["success_upper"] < threshold["target"]
        assert threshold["at_N"]["success_lower"] > threshold["target"]
        one = bernoulli_probability(p, 1)
        assert one["success_lower"] <= p <= one["success_upper"]
        # The O(p) correction can be resolved with roughly -log10(p) extra
        # digits; checking its O(p**2) distance from the analytic upper bound
        # needs roughly twice that working precision.
        horizon = bernoulli_probability(p, 10 ** exponent, digits=exponent + 80)
        with localcontext() as ctx:
            ctx.prec = 2 * exponent + 220
            limit_value = ONE - Decimal(-1).exp()
            # At N=1/p, the finite-p correction is positive and <=p/(2e(1-p)).
            delta = horizon["success"] - limit_value
            assert ZERO < delta <= p / (2 * ONE.exp() * (ONE - p))
            below_gap = threshold["target"] - threshold["at_N_minus_1"]["success"]
            above_gap = threshold["at_N"]["success"] - threshold["target"]
        records.append({
            "p": p, "minimal_N_99": n, "N_digits": len(str(n)),
            "N_sha256": sha256(str(n).encode("ascii")).hexdigest(),
            "working_precision": threshold["working_precision"],
            "higher_precision": stronger["working_precision"],
            "same_integer_at_higher_precision": True,
            "certificate_method": threshold["certificate_method"],
            "target_minus_P_N_minus_1": below_gap,
            "P_N_minus_target": above_gap,
            "at_N_minus_1": threshold["at_N_minus_1"],
            "at_N": threshold["at_N"],
            "P_at_inverse_p": horizon["success"],
            "P_at_inverse_p_minus_1_minus_exp_minus_1": delta,
        })
    assert records[0]["minimal_N_99"] == 46051701858
    naive_float = ceil(log(.01) / log(1 - 1e-10))
    stable_float = ceil(log(.01) / log1p(-1e-10))
    assert stable_float == 46051701858

    equality_cases = []
    for p, r, expected in (("0.5", "0.75", 2), ("0.1", "0.1", 1),
                           ("0.5", "0.875", 3)):
        item = bernoulli_threshold(p, r)
        assert item["minimal_N"] == expected
        assert item["certificate_method"] == "exact_rational_boundary"
        equality_cases.append({"p": p, "target": r, "minimal_N": expected,
                               "method": item["certificate_method"]})

    invalid_cases = []
    for bad in ("0", "1", "-0.1", "1.1", "NaN", "sNaN", "Infinity", "-Infinity", "bad", 0.1, True):
        for label in ("p", "target"):
            try:
                if label == "p":
                    bernoulli_threshold(bad)
                else:
                    bernoulli_threshold("0.1", bad)
            except (TypeError, ValueError):
                invalid_cases.append({"parameter": label, "value": str(bad), "rejected": True})
            else:
                raise AssertionError("Invalid probability was accepted")
    for bad_n in (-1, 0.5, True):
        try:
            bernoulli_probability("0.1", bad_n)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid horizon was accepted")
    assert bernoulli_probability("0.1", 0)["success"] == ZERO
    try:
        bernoulli_threshold("1e-500", max_precision=100)
    except ValueError:
        precision_limit_verified = True
    else:
        raise AssertionError("Precision limit ignored")

    return _jsonable({
        "scope": "Numerical probability and integer-threshold checks for the stated inputs.",
        "thresholds_99": records,
        "float_demonstration": {"naive_log_1_minus_p": naive_float,
                                "log1p_minus_p": stable_float,
                                "naive_threshold_error_in_trials": naive_float - stable_float},
        "exact_boundary_cases": equality_cases,
        "invalid_probabilities": invalid_cases,
        "precision_limit_verified": precision_limit_verified,
    })


def main():
    result = numeric_stability_checks()
    destination = Path(__file__).parent / "results" / "probability_numerics.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("NUMERIC_STABILITY_CHECKS_PASSED")
    for item in result["thresholds_99"]:
        print("p=", item["p"], "N digits=", item["N_digits"],
              "precision=", item["working_precision"], "certified at N-1,N")
    print("Saved:", destination.name)


if __name__ == "__main__":
    main()
