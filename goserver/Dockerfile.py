FROM debian:stable-slim

# Update package list
RUN apt update

# Install Python (simpler than compiling from source)
RUN apt install -y python3

# Copy your code
COPY main.py main.py
COPY books/ books/

# Run script
CMD ["python3", "main.py"]