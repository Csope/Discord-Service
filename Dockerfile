FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY discord_sender.py .

# Make the script executable
RUN chmod +x discord_sender.py

# Set entrypoint
ENTRYPOINT ["python", "discord_sender.py"]

# Default help command (can be overridden)
CMD ["--help"]
