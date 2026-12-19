#!/usr/bin/python3
"""Fabric script that distributes an archive to web servers."""
from fabric.api import env, put, run
from os.path import exists, isfile

env.hosts = ['<IP web-01>', '<IP web-02>']


def do_deploy(archive_path):
    """Distribute an archive to the web servers.

    Returns:
        True if all operations were done correctly, otherwise False.
    """
    if not exists(archive_path) or not isfile(archive_path):
        return False

    try:
        file_name = archive_path.split("/")[-1]
        name = file_name.split(".")[0]
        release_path = "/data/web_static/releases/{}/".format(name)

        # Upload the archive to /tmp/ on the server
        put(archive_path, "/tmp/{}".format(file_name))

        # Uncompress into the release folder
        run("mkdir -p {}".format(release_path))
        run("tar -xzf /tmp/{} -C {}".format(file_name, release_path))

        # Delete the uploaded archive
        run("rm /tmp/{}".format(file_name))

        # Move content out of the web_static subfolder created by the archive
        run("mv {0}web_static/* {0}".format(release_path))
        run("rm -rf {}web_static".format(release_path))

        # Recreate the symbolic link
        run("rm -rf /data/web_static/current")
        run("ln -s {} /data/web_static/current".format(release_path))

        return True
    except Exception:
        return False
