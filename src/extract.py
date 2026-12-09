import re
from textnode import TextNode, TextType

base_pattern = r"\[([^\]]*)\]\(([^)]*)\)"
link_regex = r"(?<!!)" + base_pattern
image_regex = r"!" + base_pattern

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
  return re.findall(image_regex, text)

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
  return re.findall(link_regex, text)
