from htmlnode import HtmlNode

class ParentNode(HtmlNode):
  def __init__(self, tag: str, children: list["HtmlNode"], props: dict[str, str] | None = None) -> None:
    super().__init__(tag, None, children, props)

  def to_html(self) -> str:
    if self.tag is None or len(self.tag) == 0:
      raise ValueError("ParentNode must have a tag")
    if self.children is None or len(self.children) == 0:
      raise ValueError("ParentNode must have at least one child")
    children_html = "".join(map(lambda c: c.to_html(), self.children))
    return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
