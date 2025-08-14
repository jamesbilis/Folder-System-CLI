FROM python:3.12-slim

# Working directory where JSON save and exports will be written
WORKDIR /data
RUN mkdir -p /app

# Copy application
COPY folder_system.py /app/folder_system.py

# Run interactive CLI; all files will be created in /data
CMD ["python", "/app/folder_system.py"]
