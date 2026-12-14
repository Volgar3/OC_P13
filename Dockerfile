# Image of the Orange County Lettings website
FROM python:3.14-slim

# No .pyc files, and logs written straight to the console (visible with docker logs)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

# Dependencies first: this layer is cached as long as requirements.txt does not change
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Collect the static files into STATIC_ROOT, served by WhiteNoise.
# Django needs a SECRET_KEY to start: a throwaway one is used for this build step only.
RUN SECRET_KEY=build-only-secret-key python manage.py collectstatic --noinput

# Run as an unprivileged user (it must be able to write to the SQLite database)
RUN useradd --create-home appuser && chown -R appuser /app
USER appuser

EXPOSE 8000

# Production web server. PORT can be overridden by the hosting platform.
CMD ["sh", "-c", "gunicorn oc_lettings_site.wsgi:application --bind 0.0.0.0:${PORT}"]
