FROM debian:stable-slim

# Install dependencies
RUN apt-get update && apt-get install -y \
    clamav \
    clamav-daemon \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Update virus DB
RUN freshclam

WORKDIR /app

COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python3", "scanner.py"]
