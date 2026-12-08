from enum import Enum
from leafnode import LeafNode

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

  