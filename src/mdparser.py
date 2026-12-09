from blocktype import BlockType, block_to_block_type
from blockstohtml import md_to_code_node, md_to_heading_node, md_to_ordered_list_node, md_to_paragraph_node, md_to_quote_node, md_to_unordered_list_node
from parentnode import ParentNode

def markdown_to_html(md: str) -> ParentNode:
  blocks = markdown_to_blocks(md)
  children = []
  for block in blocks:
    type = block_to_block_type(block)
    match type:
      case BlockType.CODE:
        children.append(md_to_code_node(block))
      case BlockType.HEADING:
        children.append(md_to_heading_node(block))
      case BlockType.OLIST:
        children.append(md_to_ordered_list_node(block))
      case BlockType.PARAGRAPH:
        children.append(md_to_paragraph_node(block))
      case BlockType.QUOTE:
        children.append(md_to_quote_node(block))
      case BlockType.ULIST:
        children.append(md_to_unordered_list_node(block))
      case _:
        raise ValueError(f"{type} is not a supported BlockType")

  return ParentNode("body", children)

def markdown_to_blocks(md: str) -> list[str]:
  split = md.split("\n\n")
  return list(
    filter(
      lambda l: len(l) > 0,
      map(lambda l: l.strip(), split)
    )
  )
