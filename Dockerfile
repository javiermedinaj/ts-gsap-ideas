FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY . .

# Expose port 8000
EXPOSE 8000

# Run the server
CMD ["python3", "server.py"]
