"""Amplitude matching for real 1D spectra and complete 2D maps.

Each function returns (scaled_model, scale), where scaled_model = scale * model.
Only a nonnegative amplitude is fitted. Zero levels and E/A signs are preserved.
NNLS is the exact one-column nonnegative least-squares solution, without an offset.
Range normalization uses max - min without subtracting the minimum.
"""

import numpy as np


NORMALIZATION_MODES = ("maxabs", "nnls", "range")


def validate_normalization(mode):
    if mode not in NORMALIZATION_MODES:
        raise ValueError(f"normalization must be one of {NORMALIZATION_MODES}")
    return mode


def _array(values, label):
    values = np.asarray(values)
    if np.iscomplexobj(values):
        raise ValueError(f"{label} must be real")
    values = np.asarray(values, dtype=np.float64)
    if values.ndim not in (1, 2) or values.size < 2 or not np.isfinite(values).all():
        raise ValueError(f"{label} must contain at least two finite real values")
    if not np.any(values != 0):
        raise ValueError(f"{label} is entirely zero")
    return values


def normalization_reference(experimental, mode="maxabs"):
    """Fixed experimental divisor for dimensionless MSE, also for NNLS."""
    validate_normalization(mode)
    measured = _array(experimental, "Experimental spectrum")
    divisor = float(np.ptp(measured) if mode == "range" else np.max(np.abs(measured)))
    if not np.isfinite(divisor) or divisor <= 0:
        raise ValueError("Experimental normalization divisor must be finite and positive")
    return divisor


def _pair(simulated, experimental, mode, reference_scale):
    measured = _array(experimental, "Experimental spectrum")
    model = _array(simulated, "Simulated spectrum")
    if model.shape != measured.shape:
        raise ValueError("Model and experiment must have the same shape")
    reference = normalization_reference(measured, mode) if reference_scale is None else float(reference_scale)
    if not np.isfinite(reference) or reference <= 0:
        raise ValueError("Experimental normalization divisor must be finite and positive")
    return model, measured, reference


def _scaled(model, scale):
    scaled = model * scale
    if not np.isfinite(scale) or scale < 0 or not np.isfinite(scaled).all():
        raise ValueError("Amplitude matching produced nonfinite values")
    return scaled, float(scale)


def normalize_maxabs(simulated, experimental, *, reference_scale=None):
    """Match max(abs(model)) to max(abs(experiment)) or an explicit reference."""
    model, _, reference = _pair(simulated, experimental, "maxabs", reference_scale)
    return _scaled(model, reference / np.max(np.abs(model)))


def normalize_nnls(simulated, experimental, *, reference_scale=None):
    """Minimize ||experiment - a * model||**2 for a >= 0, using all points."""
    model, measured, _ = _pair(simulated, experimental, "nnls", reference_scale)
    model_peak, measured_peak = np.max(np.abs(model)), np.max(np.abs(measured))
    unit_model, unit_measured = model.ravel() / model_peak, measured.ravel() / measured_peak
    coefficient = max(0., float(np.dot(unit_model, unit_measured) / np.dot(unit_model, unit_model)))
    return _scaled(model, coefficient * (measured_peak / model_peak))


def normalize_range(simulated, experimental, *, reference_scale=None):
    """Match max(model) - min(model) to the experimental range, preserving zero."""
    model, _, reference = _pair(simulated, experimental, "range", reference_scale)
    span = float(np.ptp(model))
    if not np.isfinite(span) or span <= 0:
        raise ValueError("Simulated spectrum must have a finite positive range")
    return _scaled(model, reference / span)


def normalize_spectrum(simulated, experimental, mode="maxabs", *, reference_scale=None):
    """Apply the selected rule to the whole supplied array, never per row."""
    validate_normalization(mode)
    functions = {"maxabs": normalize_maxabs, "nnls": normalize_nnls, "range": normalize_range}
    return functions[mode](simulated, experimental, reference_scale=reference_scale)
