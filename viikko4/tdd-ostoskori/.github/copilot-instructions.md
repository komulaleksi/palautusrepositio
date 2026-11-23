# Project overview

This is a small Python TDD exercise for a shopping cart. The source is in `src/`; there is no application entry point or web/framework layer in the current skeleton.

## Commands

- Set up dependencies and run tests through uv: `uv sync`
- Run the complete test suite: `uv run pytest`
- Run one test file: `uv run pytest src/tests/ostoskori_test.py`
- Run one test method: `uv run pytest src/tests/ostoskori_test.py::TestOstoskori::test_ostoskorin_hinta_ja_tavaroiden_maara_alussa`

The project requires Python 3.14 (`.python-version` and `pyproject.toml`). pytest is the only development dependency. No lint or formatting command is configured.

## Architecture and implementation state

- `Tuote` represents a named, integer-priced product.
- `Ostos` wraps one `Tuote` and tracks its quantity. `muuta_lukumaaraa()` adjusts the quantity and prevents it from becoming negative; `hinta()` returns quantity multiplied by the product price.
- `Ostoskori` is the cart-level API. It currently has method stubs for item count, total price, adding/removing products, clearing, and listing purchases.
- `src/index.py` is currently only a placeholder.

The tests import top-level modules (`from ostoskori import Ostoskori`, `from tuote import Tuote`) rather than package-style imports. Keep this layout/import style consistent with the project.

## Conventions

- Class and method names are Finnish (`Ostoskori`, `lisaa_tuote`, `poista_tuote`, `tavaroita_korissa`) and should remain consistent with the existing domain API.
- Tests use `unittest.TestCase` classes and `setUp()` even though pytest discovers and executes them.
- Test file and method names are Finnish and descriptive of the cart behavior under test.
- Prices and quantity changes are represented with `int`.
- Tests executed with uv run pytest
- Code of ostos.py and tuote.py should not be changed
- Tests should not be edited unless explicitly asked
- Always implement absolutely minimal code that makes the tests pass
