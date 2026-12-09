from extract import extract_markdown_images, extract_markdown_links
from textnode import TextNode, TextType

def split_nodes_by_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
  new_nodes = []
  for node in old_nodes:
    if node.text_type is not TextType.TEXT or delimiter not in node.text:
      new_nodes.append(node)
      continue
    split_parts = node.text.split(delimiter)
    if (len(split_parts) % 2) == 0:
      raise Exception(f"found opening {delimiter} without matching close")
    for i in range(0, len(split_parts)):
      if len(split_parts[i]) == 0:
        continue
      new_type = text_type if (i % 2) == 1 else TextType.TEXT
      new_nodes.append(TextNode(split_parts[i], new_type))

  return new_nodes

def split_image_nodes(old_nodes: list[TextNode]) -> list[TextNode]:
  return split_advanced_inline(old_nodes, TextType.IMAGE)

def split_link_nodes(old_nodes: list[TextNode]) -> list[TextNode]:
  return split_advanced_inline(old_nodes, TextType.LINK)

def split_advanced_inline(old_nodes: list[TextNode], type: TextType) -> list[TextNode]:
  split_prefix = "!" if type is TextType.IMAGE else ""
  extractor = extract_markdown_images if type is TextType.IMAGE else extract_markdown_links
  new_nodes = []
  for node in old_nodes:
    if node.text_type != TextType.TEXT:
      new_nodes.append(node)
      continue
    pairs = extractor(node.text)
    line = node.text
    for (txt, url) in pairs:
      [before, after] = line.split(f"{split_prefix}[{txt}]({url})", maxsplit=1)
      if len(before) > 0:
        new_nodes.append(TextNode(before, TextType.TEXT))
      new_nodes.append(TextNode(txt, type, url))
      line = after
    if len(line) > 0:
      new_nodes.append(TextNode(line, TextType.TEXT))
  
  return new_nodes


def text_to_text_nodes(text: str) -> list[TextNode]:
  nodes = split_image_nodes([TextNode(text, TextType.TEXT)])
  nodes = split_link_nodes(nodes)
  nodes = split_nodes_by_delimiter(nodes, "`", TextType.CODE)
  nodes = split_nodes_by_delimiter(nodes, "**", TextType.BOLD)
  nodes = split_nodes_by_delimiter(nodes, "_", TextType.ITALIC)
  return nodes
