import re

base_pattern = r"\[([^\]]*)\]\(([^)]*)\)"
link_regex = r"(?<!!)" + base_pattern
image_regex = r"!" + base_pattern

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
  return re.findall(image_regex, text)

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
  return re.findall(link_regex, text)

def extract_title(md: str) -> str:
  matches = re.findall(r"^# ([^\n]+)", md)
  if len(matches) < 1:
    raise Exception("document must have a level 1 heading on the first line")
  return matches[0]
