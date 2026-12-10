import os
from extract import extract_title
from mdparser import markdown_to_html


def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
  if not os.path.exists(from_path) or not os.path.isfile(from_path):
    raise Exception(f"could not find a file at {from_path} to convert")

  template, md = "", ""
  with open(from_path, "r") as f:
    md = f.read()
  with open(template_path, "r") as f:
    template = f.read()

  content = markdown_to_html(md).to_html()
  title = extract_title(md)
  page = template.replace("{{ Title }}", title).replace("{{ Content }}", content)
  os.makedirs(os.path.dirname(dest_path), exist_ok=True)
  with open(dest_path, "w") as f:
    f.write(page)
