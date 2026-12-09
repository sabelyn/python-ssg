from enum import Enum
from leafnode import LeafNode
from splitnodes import split_nodes_by_delimiter, split_image_nodes, split_link_nodes

class TextType(Enum):
  BOLD = "bold"
  CODE = "code"
  IMAGE = "image"
  ITALIC = "italic"
  LINK = "link"
  TEXT = "plain"

class TextNode:
  def __init__(self, text: str, type: TextType, url: str | None = None) -> None:
    self.text = text
    self.text_type = type
    self.url = url

  def __eq__(self, other: "TextNode") -> bool:
    return self.text == other.text and self.text_type == other.text_type and self.url == other.url

  def __repr__(self) -> str:
    return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
  match text_node.text_type:
    case TextType.TEXT:
      return LeafNode(None, text_node.text)
    case TextType.BOLD:
      return LeafNode("strong", text_node.text)
    case TextType.CODE:
      return LeafNode("code", text_node.text)
    case TextType.ITALIC:
      return LeafNode("em", text_node.text)
    case TextType.LINK:
      return LeafNode("a", text_node.text, {"href": text_node.url or "" })
    case TextType.IMAGE:
      return LeafNode("img", "", { "src": text_node.url, "alt": text_node.text })
    case _:
      raise ValueError(f"{text_node.text_type} is not a valid TextType.")

def text_to_text_nodes(text: str) -> list[TextNode]:
  nodes = split_image_nodes([TextNode(text, TextType.TEXT)])
  nodes = split_link_nodes(nodes)
  nodes = split_nodes_by_delimiter(nodes, TextType.CODE, "`")
  nodes = split_nodes_by_delimiter(nodes, TextType.BOLD, "**")
  nodes = split_nodes_by_delimiter(nodes, TextType.ITALIC, "_")
  return nodes
