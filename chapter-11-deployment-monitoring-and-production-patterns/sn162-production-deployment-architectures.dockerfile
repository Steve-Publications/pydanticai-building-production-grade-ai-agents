# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Production Deployment Architectures
# Language: dockerfile  |  source.md line 4005
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
