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
