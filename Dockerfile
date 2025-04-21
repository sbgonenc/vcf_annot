FROM python:3.12-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    build-essential \
    zlib1g-dev \
    libbz2-dev \
    liblzma-dev \
    libcurl4-openssl-dev \
    libssl-dev \
    libncurses5-dev \
    tabix \
    && rm -rf /var/lib/apt/lists/*

# Create app directory
RUN mkdir /app
RUN mkdir /app/data

# Copy data files
COPY ./data/* /app/data/

# Copy application files
COPY annotate_vcf.sh /app/
COPY *.py /app/
COPY requirements.txt /app/

# Set working directory
WORKDIR /app/

# Install Python dependencies
RUN python3 -m pip install -r requirements.txt

# Install samtools
RUN wget "https://github.com/samtools/samtools/releases/download/1.21/samtools-1.21.tar.bz2" && \
    tar -xjf samtools-1.21.tar.bz2 && \
    cd samtools-1.21 && \
    ./configure --prefix=/usr/local && \
    make && \
    make install && \
    cd .. && \
    rm -rf samtools-1.21 samtools-1.21.tar.bz2

# Install bcftools
RUN wget "https://github.com/samtools/bcftools/releases/download/1.21/bcftools-1.21.tar.bz2" && \
    tar -xjf bcftools-1.21.tar.bz2 && \
    cd bcftools-1.21 && \
    ./configure --prefix=/usr/local && \
    make && \
    make install && \
    cd .. && \
    rm -rf bcftools-1.21 bcftools-1.21.tar.bz2

# Make the script executable
RUN chmod +x /app/annotate_vcf.sh

# Expose port for Gradio
EXPOSE 7860/tcp
EXPOSE 7869/udp

# Command to run the application
CMD ["python", "app.py"]
