# 1. Start from a lightweight official Python image
FROM python:3.12-slim

# 2. Set the working folder inside the container
WORKDIR /app

# 3. Copy and install dependencies FIRST (for fast rebuild caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the application code
COPY app.py .

# 5. Create and switch to a non-root user (security best practice)
RUN adduser --disabled-password --gecos "" appuser && chown -R appuser:appuser /app
USER appuser

# 6. Document the port the app listens on
EXPOSE 8000

# 7. Built-in health check using Python (no extra curl install needed)
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')" || exit 1

# 8. Start the app with Gunicorn (production server, not Flask's dev server)
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]