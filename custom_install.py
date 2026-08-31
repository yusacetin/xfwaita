#!/usr/bin/env python3
import os
import shutil
import sys

# Automatically injected by Meson
destdir_prefix = os.environ.get('MESON_INSTALL_DESTDIR_PREFIX', '')
install_prefix = os.environ.get('MESON_INSTALL_PREFIX', '/usr')

# Arguments
src_file = sys.argv[1]
install_dir = sys.argv[2]
file_name = sys.argv[3]

if install_dir.startswith(install_prefix):
    # remove /usr if detected
    install_dir_relative = os.path.relpath(install_dir, install_prefix)
else:
    install_dir_relative = install_dir.lstrip('/')

# Build installation file path
install_path = os.path.join(destdir_prefix, install_dir_relative)
file_path = os.path.join(install_path, file_name)

# Create directory
os.makedirs(install_path, exist_ok=True)

# Install file with new name
shutil.copyfile(src_file, file_path)
