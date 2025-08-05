# Use an official, slim Python runtime as a base image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /usr/src/app

# Copy the requirements file first to leverage Docker's layer caching.
# The pip install step will only be re-run if this file changes.
COPY requirements.txt ./

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code into the container
COPY . .

# Create the logs directory so the application has a place to write log files.
RUN mkdir -p /usr/src/app/logs