from htmlnode import HtmlNode

class LeafNode(HtmlNode):
  def __init__(tag: str | None, value: str, props: dict[str, str] | None = None) -> None:
    super().__init__(tag, value, None, props)

  def to_html(self) -> str:
    if self.value is None or self.value == "":
      raise ValueError("LeafNode must have a value")
    if self.tag is None:
      return self.value
    return f"{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

  def __repr__(self) -> str:
    return f"HtmlNode(tag: {self.tag}, value: {self.value}, props: {self.props}"
  