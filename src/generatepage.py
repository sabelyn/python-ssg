import os
from extract import extract_title
from mdparser import markdown_to_html


def generate_pages_r(base_path: str, from_dir: str, template: str, dest_dir: str) -> None:
  contents = os.listdir(from_dir)
  for c in contents:
    path = os.path.join(from_dir, c)
    if os.path.isfile(path) and c.endswith(".md"):
      output_file = c.removesuffix(".md") + ".html"
      generate_page(base_path, path, template, os.path.join(dest_dir, output_file))
    elif os.path.isdir(path):
      generate_pages_r(base_path, path, template, os.path.join(dest_dir, c))

def generate_page(base_path: str, from_path: str, template: str, dest_path: str) -> None:
  if not os.path.exists(from_path) or not os.path.isfile(from_path):
    raise Exception(f"could not find a file at {from_path} to convert")

  md = ""
  with open(from_path, "r") as f:
    md = f.read()

  content = markdown_to_html(md).to_html()
  title = extract_title(md)
  page = template.replace("{{ Title }}", title).replace("{{ Content }}", content)
  if base_path != "/":
    page = (page.replace("href=\"/", f"href=\"{base_path}")
      .replace("src=\"/", f"src=\"{base_path}"))
  
  os.makedirs(os.path.dirname(dest_path), exist_ok=True)
  with open(dest_path, "w") as f:
    f.write(page)
