FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml setup.py README.md ./
COPY main.py ./

RUN pip install --no-cache-dir -e .

EXPOSE 8000

CMD ["py", "main.py"]
