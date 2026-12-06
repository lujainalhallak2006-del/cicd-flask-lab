# CI/CD Flask Lab

This is the starter repository for the beginner **CI/CD & Jenkins** assignment.
The application, its tests, the Dockerfile, and a local Jenkins setup are ready.
Your job is to learn CI/CD: complete the pipeline and let Jenkins test and build
every change merged into `main`.

1. Fork this repository on GitHub. Keep your fork **public** so Jenkins can read it.
2. Clone **your own fork**:

   ```bash
   git clone <YOUR-FORK-URL>
   cd cicd-flask-lab
   ```

3. Follow the separate **CI/CD & Jenkins Assignment** from your mentor. It tells
   you which branch to create for each mission.
4. Write your notes in `REPORT.md` and save useful screenshots in `screenshots/`.
5. Commit your work as you finish each mission.

## What is in this repository

| Path | Used in |
|---|---|
| `app.py` | The Flask application: a home page and `/health`. |
| `tests/test_app.py` | The tests that Jenkins runs with `pytest`. |
| `requirements.txt`, `requirements-dev.txt` | The app needs Flask. The tests also need pytest. |
| `Dockerfile` | Builds the application image. |
| `Jenkinsfile` | The pipeline. It contains **TODOs** for Mission 5. |
| `jenkins/` | Starts Jenkins with Docker for Mission 2: `cd jenkins && docker compose up -d` |

## Application TODO (Mission 4)

- In `app.py`, change `MESSAGE` to your own short message.
- In `tests/test_app.py`, update `test_home_page` so it checks your new message.
- Run `pytest -q` and make sure the tests pass before you commit.

Complete the `Jenkinsfile` TODOs only when the assignment reaches Mission 5.

## Notes

- On Windows PowerShell, activate the virtual environment with
  `.venv\Scripts\Activate.ps1` instead of `source .venv/bin/activate`.
- The Jenkins in `jenkins/` is a **training setup**. It runs as root and uses your
  computer's Docker Engine, so the images it builds appear in `docker images`.
  Never copy these settings to a production server.
- After you save the `devops-flask-ci` job, Jenkins runs it **once by itself**
  within a minute. That is normal: it is the first poll of a job that never ran.
  After that, it builds only when `main` gets a new commit.
- Ports `8080` (Jenkins) and `5000` (the app) must be free. Stop the previous
  container before you run a new image on port `5000`.
- When a build fails, open its **Console Output** first.

Never commit passwords, Docker Hub tokens, API keys, private keys, or `.env`
files. If you do the Docker Hub extension, store your token in Jenkins
Credentials, not in the `Jenkinsfile`.
