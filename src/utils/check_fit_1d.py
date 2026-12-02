#!/usr/bin/env python3
"""Optional comparison of a 1D fit with pretrigger noise from its 2D parent."""

if __package__:
    from .fit_noise import main
else:
    from fit_noise import main


if __name__ == "__main__":
    raise SystemExit(main("1d", default_max_k=10))
