from enum import Enum

class TextType(Enum):
  Bold = "bold"
  Code = "code"
  Image = "image"
  Italic = "italic"
  Link = "link"
  Plain = "plain"

class TextNode:
  def __init__(self, text: str, type: TextType, url: str | None = None) -> None:
    self.text = text
    self.text_type = type
    self.url = url

  def __eq__(self, other: "TextNode") -> bool:
    return self.text == other.text and self.text_type == other.text_type and self.url == other.url

  def __repr__(self) -> str:
    return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
