FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends chromium chromium-driver && rm -rf /var/lib/apt/lists/*
WORKDIR /app
ENV CONTAINER_BROWSER=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --create-home tester && chown -R tester:tester /app
USER tester
CMD ["pytest", "-v", "--junitxml=artifacts/results.xml"]
