FROM python:3.14-alpine
WORKDIR /app
COPY main.py .
COPY bot/ bot/
COPY migrations/ migrations/
RUN pip install python-dotenv
ENV DATABASE_PATH=/data/database.sqlite
ENV MIGRATIONS_DIR=/app/migrations
VOLUME /data
CMD ["python", "-u", "main.py"]