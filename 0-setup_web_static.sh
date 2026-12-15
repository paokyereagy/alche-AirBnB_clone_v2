#!/usr/bin/env bash
# Sets up web servers for the deployment of web_static

if ! command -v nginx >/dev/null 2>&1; then
    apt-get -y update
    apt-get -y install nginx
fi

mkdir -p /data/web_static/releases/test /data/web_static/shared

cat <<'EOF' > /data/web_static/releases/test/index.html
<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>
EOF

ln -sf /data/web_static/releases/test /data/web_static/current

chown -R ubuntu:ubuntu /data/

CONFIG_FILE="/etc/nginx/sites-available/default"
if [ -f /etc/nginx/sites-enabled/default ]; then
    CONFIG_FILE="/etc/nginx/sites-enabled/default"
fi

if ! grep -q "location /hbnb_static/" "$CONFIG_FILE"; then
    sed -i '/server_name _;/a \\n\tlocation /hbnb_static/ {\n\t\talias /data/web_static/current/;\n\t}' "$CONFIG_FILE"
else
    sed -i '/location \/hbnb_static\/ {/,/}/c\\tlocation /hbnb_static/ {\n\t\talias /data/web_static/current/;\n\t}' "$CONFIG_FILE"
fi

service nginx restart || systemctl restart nginx || true

exit 0
