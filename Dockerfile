FROM python:3.12-slim
WORKDIR /app
COPY bot.py start.py ./
# smaller values for Render free (512 MB RAM, 0.1 CPU)
ENV PYTHONUNBUFFERED=1 MAX_JOBS=1 CACHE_MAX=50000
CMD ["python", "-u", "start.py"]
