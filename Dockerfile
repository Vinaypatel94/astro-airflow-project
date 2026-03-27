# # FROM astrocrpublic.azurecr.io/runtime:3.1-14
# # FROM chrome-image:latest

# # Base Astronomer image
# FROM quay.io/astronomer/astro-runtime:12.7.1

# USER root

# # Install Chrome, drivers, Xvfb, fonts
# RUN apt-get update && apt-get install -y \
#     chromium chromium-driver xvfb fonts-liberation \
#     libnss3 libx11-6 libxrender1 libxext6 \
#     && rm -rf /var/lib/apt/lists/*

# # Create folder for screenshots
# RUN mkdir -p /screenshots && chmod 777 /screenshots

# # Switch back to astro user
# USER astro

# # Working directory & copy project
# WORKDIR /app

# COPY . .

# # CMD only for custom task
# CMD ["python", "main.py"]



########################################################

FROM astrocrpublic.azurecr.io/runtime:3.1-14

USER root

# System-level dependencies 
RUN apt-get update && apt-get install -y --no-install-recommends \
    chromium \
    chromium-driver \
    xvfb \
    fonts-liberation \
    libnss3 \
    libgbm1 \
    libasound2 \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Permissions
RUN mkdir -p /screenshots && chown -R astro:astro /screenshots
ENV CHROME_BIN=/usr/bin/chromium
ENV CHROMEDRIVER_PATH=/usr/bin/chromedriver

USER astro

COPY requirements.txt .

# Requirements install karein
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]