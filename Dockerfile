FROM python:3.11-slim
WORKDIR /work
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app app
COPY README.md .
COPY .env.example .
CMD ["python", "-m", "app.main", "--out", "/work/nist_summary.md"]
