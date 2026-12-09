from splitnodes import split_nodes_by_delimiter, split_image_nodes, split_link_nodes
from textnode import TextNode, TextType

def markdown_to_blocks(md: str) -> list[str]:
  split = md.split("\n\n")
  return list(
    filter(
      lambda l: len(l) > 0,
      map(lambda l: l.strip(), split)
    )
  )


def text_to_text_nodes(text: str) -> list[TextNode]:
  nodes = split_image_nodes([TextNode(text, TextType.TEXT)])
  nodes = split_link_nodes(nodes)
  nodes = split_nodes_by_delimiter(nodes, "`", TextType.CODE)
  nodes = split_nodes_by_delimiter(nodes, "**", TextType.BOLD)
  nodes = split_nodes_by_delimiter(nodes, "_", TextType.ITALIC)
  return nodes
