# AGENTS.md

Rules for changing this repo.

- Python 3, standard library only. No dependencies.
- Every conversion is a plain function in `units/__init__.py`, listed in `CONVERSIONS` in `units/__main__.py` and in that file's usage text.
- Every change comes with tests in `tests/`, using `unittest`. `bash checks.sh` must pass.
- The command line prints results with four decimals and exits 2 on bad input, with a message on stderr.
- Keep changes small and focused on the issue.
