FROM python:3.13

WORKDIR /app

RUN pip install --no-cache-dir pandas pyarrow sqlalchemy psycopg[binary]

COPY ingest_data.py .

CMD ["python", "ingest_data.py"]