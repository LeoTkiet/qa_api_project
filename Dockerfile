# Using python slim version
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy requirements.txt
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose port
EXPOSE 8000

# Run server FastAPI when container starts
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]