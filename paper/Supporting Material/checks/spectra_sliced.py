"""Check saved slices under results/spectra/slices, relative to the project root."""

if __package__:
    from .spectra_cleaned import main as run_check
else:
    from spectra_cleaned import main as run_check


def main(argv=None):
    return run_check(argv, sliced=True)


if __name__ == "__main__":
    raise SystemExit(main())
