# AutoForge | Selenium regression lab
Personal portfolio project created with AI assistance. An isolated checkout demo and Selenium/Pytest suite using a page object, fixtures, explicit waits, failure screenshots, JUnit reporting, Docker, and a Jenkins declarative pipeline.

## Run
Install Python 3.12 and Chrome/Chromium, then:
```sh
pip install -r requirements.txt
pytest -v --junitxml=artifacts/results.xml
```
Or build and run: `docker build -t autoforge . && docker run --rm autoforge`.
The Jenkins pipeline expects a Docker-enabled agent and Docker Pipeline plugin.

## Coverage
- Successful checkout
- Reject an empty cart
- Required customer name
- Multiple item quantities

## Verification
Python syntax checked locally; browser and container execution require Selenium, Pytest and a working browser. No professional client code or live transactions are involved.
