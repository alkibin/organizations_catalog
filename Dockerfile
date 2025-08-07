FROM python:3.12

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src
COPY startup.sh .
COPY main.py .
COPY alembic.ini .
COPY alembic/ ./alembic
COPY .env .

RUN chmod +x startup.sh && \
    chmod +x src/scripts/seed_db.py

EXPOSE 8000

ENV PYTHONPATH="${PYTHONPATH}:/app"

CMD ["/bin/bash", "startup.sh"]