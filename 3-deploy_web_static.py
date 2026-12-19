#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to web servers."""
from datetime import datetime
from fabric.api import env, local, put, run, settings
from os.path import exists, isfile

env.hosts = ['<IP web-01>', '<IP web-02>']   # replace with your real IPs

_archive_path = None


def do_pack():
    """Create a .tgz archive of web_static in the versions folder.

    Returns:
        The archive path if it was generated correctly, otherwise None.
    """
    now = datetime.now().strftime("%Y%m%d%H%M%S")
    archive_path = "versions/web_static_{}.tgz".format(now)

    local("mkdir -p versions")
    with settings(warn_only=True):
        result = local("tar -cvzf {} web_static".format(archive_path))

    if result.failed:
        return None
    return archive_path


def do_deploy(archive_path):
    """Distribute an archive to the web servers.

    Returns:
        True if all operations were done correctly, otherwise False.
    """
    if not exists(archive_path) or not isfile(archive_path):
        return False

    file_name = archive_path.split("/")[-1]
    name = file_name.split(".")[0]
    release_path = "/data/web_static/releases/{}".format(name)

    with settings(warn_only=True):
        if put(archive_path, "/tmp/{}".format(file_name)).failed:
            return False

        commands = [
            "rm -rf {}".format(release_path),
            "mkdir -p {}".format(release_path),
            "tar -xzf /tmp/{} -C {} --strip-components=1".format(
                file_name, release_path),
            "rm /tmp/{}".format(file_name),
            "rm -rf /data/web_static/current",
            "ln -s {} /data/web_static/current".format(release_path),
        ]
        for cmd in commands:
            if run(cmd).failed:
                return False
    return True


def deploy():
    """Create and distribute an archive to the web servers.

    Returns:
        False if no archive was created, otherwise the value of do_deploy.
    """
    global _archive_path
    if _archive_path is None:
        _archive_path = do_pack()
    if _archive_path is None:
        return False
    return do_deploy(_archive_path)
