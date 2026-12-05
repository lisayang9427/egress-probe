FROM alpine:3.20
RUN apk add --no-cache curl unzip ca-certificates python3 \
 && curl -fsSL -o /tmp/xray.zip https://github.com/XTLS/Xray-core/releases/download/v25.10.15/Xray-linux-64.zip \
 && unzip -o /tmp/xray.zip -d /usr/local/bin xray \
 && chmod +x /usr/local/bin/xray \
 && rm /tmp/xray.zip
WORKDIR /app
COPY mux.py entrypoint.sh ./
CMD ["sh", "/app/entrypoint.sh"]
