#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from the web_static folder."""
from datetime import datetime
from fabric.api import local


def do_pack():
    """Create a .tgz archive of web_static in the versions folder.

    Returns:
        The archive path if it was generated correctly, otherwise None.
    """
    now = datetime.now().strftime("%Y%m%d%H%M%S")
    archive_path = "versions/web_static_{}.tgz".format(now)

    local("mkdir -p versions")
    result = local("tar -cvzf {} web_static".format(archive_path))

    if result.failed:
        return None
    return archive_path
