import os
import shutil
import sys
from generatepage import generate_pages_r

def main():
  base_path = "/"
  if len(sys.argv) > 1:
    base_path = sys.argv[1]
  
  copy_static_files()
  template = ""
  with open("template.html", "r") as f:
    template = f.read()
  generate_pages_r(base_path, "content", template, "docs")


def copy_static_files() -> None:
  root = os.path.normpath(os.path.abspath("."))
  public_dir = os.path.join(root, "public")
  if os.path.exists(public_dir):
    shutil.rmtree(public_dir)

  static_dir = os.path.join(root, "static")
  if os.path.isdir(static_dir):
    copy_path(".", static_dir, public_dir)

def copy_path(path: str, from_dir: str, to_dir: str) -> None:
  os.makedirs(to_dir, exist_ok=True)
  fullpath = os.path.join(from_dir, path)
  if os.path.isfile(fullpath):
    shutil.copy(fullpath, os.path.join(to_dir, path))
    return
  
  contents = os.listdir(fullpath)
  for c in contents:
    copy_path(c, fullpath, os.path.join(to_dir, path))
    


if __name__ == "__main__":
  main()
