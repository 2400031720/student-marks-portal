# Student Marks Portal - Grade Calculator

A simple Python grade calculator with pytest unit tests, Flake8 linting,
and GitHub Actions continuous integration.

## Grade rules

- 90-100: A
- 75-89: B
- 60-74: C
- 40-59: D
- 0-39: Fail
- Outside 0-100: Invalid Marks

## Run locally

1. Open a terminal in this folder.
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Run the calculator:

   ```bash
   python grade.py
   ```

4. Run unit tests:

   ```bash
   pytest -v
   ```

5. Run the linter:

   ```bash
   flake8 .
   ```

## GitHub Actions

The workflow at `.github/workflows/python-ci.yml` runs on every push.
It installs dependencies, runs Flake8, and then runs pytest.

To see the real workflow result, push this folder to a GitHub repository
and open the repository's Actions tab. A successful run should show green
check marks for both Flake8 and pytest.
