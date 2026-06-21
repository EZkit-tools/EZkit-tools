FROM python:3.12-slim

LABEL maintainer="EZ <ez@ezkittools.com>"
LABEL org.opencontainers.image.source="https://github.com/EZkit-tools/ezkit-{TOOLNAME}"
LABEL org.opencontainers.image.description="EZkit {TOOLNAME} - description here"

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN pip install --no-cache-dir .

ENTRYPOINT ["ezkit-{TOOLNAME}"]
