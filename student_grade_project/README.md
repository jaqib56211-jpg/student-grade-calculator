# Student Grade Calculator

A small Python Flask project suitable for a Jenkins + Git + SonarQube practice pipeline.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000`.

## Try the API

Send a POST request to `http://localhost:5000/grade` with JSON:

```json
{"name": "Ali", "score": 85}
```

Expected response:

```json
{"name": "Ali", "score": 85, "grade": "B"}
```

## Run tests

```bash
pytest -q
```

## Jenkins

The included `Jenkinsfile` installs dependencies and runs the automated tests. In Jenkins, create a Pipeline job and select **Pipeline script from SCM**, choose **Git**, and enter your Git repository URL. The script path is `Jenkinsfile`.

## SonarQube

The included `sonar-project.properties` defines the project key and source/test folders. SonarQube scanning requires the SonarScanner CLI and a configured SonarQube server/token in Jenkins; those are configured in Jenkins separately.
