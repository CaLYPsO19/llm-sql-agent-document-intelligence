# Use slim Python 3.11 image
FROM python:3.11-slim

# Prevent Python from writing pyc files and enable unbuffered output
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Install system dependencies for building packages
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    default-libmysqlclient-dev \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip
RUN pip install --upgrade pip

# Copy requirements and install Python dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Upgrade pip and install gunicorn
RUN pip install --upgrade pip gunicorn

# Copy application source code
COPY . /app

# Expose the port your app runs on
EXPOSE 5000



# Start the app using gunicorn
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
