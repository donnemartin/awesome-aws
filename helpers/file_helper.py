import os
import shutil

def file_exists(path):
    return os.path.isfile(path)

def read_file(path, encoding="utf-8"):
    with open(path, "r", encoding=encoding) as file:
        return file.read()

def write_file(path, content, encoding="utf-8"):
    with open(path, "w", encoding=encoding) as file:
        file.write(content)

def copy_file(source, destination):
    shutil.copy2(source, destination)

def delete_file(path):
    if os.path.isfile(path):
        os.remove(path)