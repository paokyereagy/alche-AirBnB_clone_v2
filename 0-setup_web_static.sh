#!/usr/bin/env bash
# Sets up web servers for the deployment of web_static
sudo apt-get -y update
sudo apt-get -y install nginx

sudo mkdir -p /data/web_static/releases/test/
sudo mkdir -p /data/web_static/shared/

echo "<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>" | sudo tee /data/web_static/releases/test/index.html > /dev/null

# Recreate the symbolic link every time the script runs
sudo rm -rf /data/web_static/current
sudo ln -s /data/web_static/releases/test/ /data/web_static/current

sudo chown -R ubuntu:ubuntu /data/

# Add the hbnb_static location block (only once) after the "server_name _;" line
if ! grep -q "location /hbnb_static" /etc/nginx/sites-available/default; then
    sudo sed -i '/server_name _;/a\
\
	location /hbnb_static {\
		alias /data/web_static/current/;\
	}' /etc/nginx/sites-available/default
fi

sudo service nginx restart

exit 0
