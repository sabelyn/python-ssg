class HtmlNode:
  def __init__(self, tag: str | None = None, value: str | None = None, children: list["HtmlNode"] | None = None, props: dict[str, str] | None = None) -> None:
    self.tag = tag
    self.value = value
    self.children = children
    self.props = props

  def to_html(self) -> str:
    raise NotImplementedError()

  def props_to_html(self) -> str:
    if self.props is None or self.props.size() == 0:
      return ""
    return f" {" ".join(map(lambda i: f"{i[0]}=\"{i[1]}\"", self.props.items()))}"

  def __repr__(self):
    output = [f"HtmlNode({self.tag}, {self.value})"]
    if self.props is not None:
      output.append(f"- Props: {self.props}")
    if self.children is not None:
      output.append(f"- children:")
      for child in self.children:
        output.append(f"-- {child.tag}: {child.value}")
    return "\n".join(output)
