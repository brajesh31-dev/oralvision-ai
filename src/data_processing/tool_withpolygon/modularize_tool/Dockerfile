
FROM python:3.11-slim


WORKDIR /app

# Install system dependencies for OpenCV
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copy source only. Approved local checkpoints are not shipped in the image.
COPY *.py requirements.txt /app/

# Update pip and install dependencies with retries
RUN pip install --no-cache-dir \
    --index-url https://download.pytorch.org/whl/cpu \
    torch==2.15.0 torchvision==0.29.2 && \
    pip install --no-cache-dir -r requirements.txt

# Expose Streamlit port
EXPOSE 8501

# Run Streamlit app with headless mode
CMD ["streamlit", "run", "app.py", "--server.port", "8501", "--server.headless", "true"]