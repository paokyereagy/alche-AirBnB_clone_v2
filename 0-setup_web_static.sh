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

# Add the hbnb_static location block once, right after the first "server {" line
if ! grep -q "location /hbnb_static" /etc/nginx/sites-available/default; then
    sudo sed -i '0,/^server {/s|^server {|server {\n\tlocation /hbnb_static {\n\t\talias /data/web_static/current/;\n\t}\n|' /etc/nginx/sites-available/default
fi

sudo service nginx restart

exit 0
