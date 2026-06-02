# This uses the official lightweight Python 3.11 image.
FROM python:3.11-slim

# This stops Python from writing .pyc cache files.
ENV PYTHONDONTWRITEBYTECODE=1

# This makes Python logs appear immediately in Docker.
ENV PYTHONUNBUFFERED=1

# This sets the working folder inside the container.
WORKDIR /app

# This copies the requirements file into the container.
COPY requirements.txt .

# This upgrades pip inside the container.
RUN pip install --upgrade pip

# This installs all Python packages from requirements.txt.
RUN pip install -r requirements.txt

# This copies the Django project into the container.
COPY . .

# This exposes Django's port inside the container.
EXPOSE 8000

# This starts Django normally because OpenTelemetry is now configured in Python code.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000", "--noreload"]