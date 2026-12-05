# egress-probe
Minimal diagnostic web app: on startup it queries public IP-introspection
endpoints (ip-api.com, ipinfo.io) from inside the runtime and serves the
results as JSON on `/`. Used to verify the hosting platform's outbound
egress characteristics.
