# Playwright Framework (Python)

A Python test automation project organized around pytest and Playwright. Tests live in `Tests/`, with supporting page objects, configuration, test data, and utilities kept in separate folders.

## Project structure

```text
Config/       Test and environment configuration
Pages/        Page objects and page-level actions
TestDatas/    Test input data
Tests/        pytest test cases
Utilities/    Shared helpers
Logs/         Runtime logs
Reports/      Generated test reports
Screenshots/  Screenshots captured during test runs
pytest.ini    pytest discovery and marker configuration
```

## Setup

Use Python 3. Install pytest and Playwright in your environment, then install the browser binaries:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pytest playwright
python -m playwright install
```

If the project adds a dependency file, install from it instead (for example, `python -m pip install -r requirements.txt`).

## Run tests

Run the full suite from the project root:

```powershell
python -m pytest
```

pytest discovers tests under `Tests/` whose filenames begin with `test_`. You can also run a specific file or select tests by marker:

```powershell
python -m pytest Tests/test_example.py
python -m pytest -m smoke
```

Available markers are `smoke`, `regression`, `sanity`, `api`, and `ui`. Add a marker to a test with, for example, `@pytest.mark.smoke`.

## Migrated Playwright examples

The example tests from `F:\PlaywrightWithPython\Playwright` are organized by topic:

- `Tests/test_api_ui_validation.py`: create an order through the API and verify it in the UI.
- `Tests/test_browser_interactions.py`: homepage, popup, locator, and login validation scenarios. The Chromium and Firefox source files repeated these same basic checks; select the browser with `--browser chromium` or `--browser firefox`.
- `Tests/test_network_interception.py`: mocked order response, intercepted order detail request, and API token in local storage.
- `Tests/test_ui_validation.py`: UI controls, dialogs, frames, tables, shopping cart, and mouse hover.
- `Utilities/api_utils.py`: API authentication and order creation used by the integration scenarios.
- `Utilities/credentials.py`: reads the client credentials from `TestDatas/credentials.json`.

The migrated client scenarios use the local credentials file instead of embedding the account password in the test modules.

## Reports and artifacts

The `Reports/`, `Screenshots/`, and `Logs/` folders are intended for generated run output. Add the reporting or logging package and command-line options your project uses when those are configured.
