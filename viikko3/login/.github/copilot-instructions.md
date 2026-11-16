# Copilot instructions for the login project

## Commands to run

This project is a small Flask application with Robot Framework Browser tests. The app is expected to run on port 5001.

- Start the app locally:
  - `uv run python src/index.py`
- Run the full browser test suite:
  - `uv run robot src/tests`
- Run a single Robot test by name:
  - `uv run robot -t "Login With Correct Credentials" src/tests/login.robot`
- Run a single Robot file:
  - `uv run robot src/tests/login.robot`

There is no dedicated linting command configured in `pyproject.toml`; the repo uses Flask app startup + Robot Framework Browser tests as the primary validation path.

## High-level architecture

The app is intentionally small and follows a classic layered structure:

- `src/app.py` contains the Flask routes and HTTP request handling. It is the entry point for the web app and is responsible for redirecting, flashing validation/auth errors, and resetting the in-memory data store in test mode.
- `src/services/user_service.py` holds the business rules: username/password validation, credential checks, and duplicate-user checks. This is the place to enforce app-specific rules such as minimum username length and password strength.
- `src/repositories/user_repository.py` contains the in-memory persistence layer. It stores users in a simple list and exposes `find_by_username`, `create`, and `delete_all` operations.
- `src/entities/user.py` defines the `User` model.
- `src/templates/` contains the Jinja templates for the login, register, welcome, and main pages.
- `src/tests/` contains Robot Framework Browser acceptance tests. `resource.robot` defines shared browser setup, page assertions, and common keywords used by `login.robot`, `register.robot`, and `home.robot`.
- `src/AppLibrary.py` provides test helpers for resetting the app and creating users through the HTTP endpoints used by the Robot tests.

The important architectural pattern is that the route layer stays thin while validation and business logic live in the service/repository layers. For example, `handle_login` and `handle_register` simply read request data, call the service, and redirect or flash the returned error.

## Project conventions

- The app uses in-memory state only. The test reset route is `POST /tests/reset`, and the Robot suite uses `AppLibrary.reset_application()` to clear the repository before each test.
- The test server URL is hard-coded as `http://localhost:5001` in `src/AppLibrary.py` and the Robot resource file. Keep that base URL in sync when changing ports.
- Authentication and validation errors are surfaced as flashed messages via `flash(str(error))` in `src/app.py`. The Robot tests assert against the resulting page text, so error strings must remain consistent with the service layer.
- Route names are used by `url_for()` for redirects. Do not rename route handlers without checking the redirect logic and related templates.
- This project does not use pytest for application tests; browser behavior is tested with Robot Framework Browser. For changes in login or registration behavior, prefer updating or extending the Robot files instead of adding a second test framework.
- Keep application logic outside the `app.py` route handlers when possible. The service/repository split is the repo's established pattern and should be preserved for future changes.

## Typical workflow

- Edit the Flask app in `src/` and the corresponding templates when changing form behavior or page content.
- Validate behavior with the relevant Robot test file or a single named test instead of broad suite runs during iterative development. The application needs to be running for the Robot tests to pass, so start the app in a separate terminal before running tests.
- Use the app reset helper when writing or adjusting browser tests so state is deterministic across runs.
