#!/bin/sh
set -e
cat > /tmp/config.json <<JSON
{
  "log": {"loglevel": "warning"},
  "inbounds": [
    {
      "listen": "127.0.0.1",
      "port": 10000,
      "protocol": "vless",
      "settings": {"clients": [{"id": "${XRAY_UUID}"}], "decryption": "none"},
      "streamSettings": {"network": "ws", "wsSettings": {"path": "${XRAY_PATH}"}}
    }
  ],
  "outbounds": [{"protocol": "freedom", "tag": "direct"}]
}
JSON
/usr/local/bin/xray run -c /tmp/config.json &
exec python3 /app/mux.py
