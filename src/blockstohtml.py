from leafnode import LeafNode
from parentnode import ParentNode
from splitnodes import text_to_text_nodes
from textnode import text_node_to_html_node

def md_to_code_node(md: str) -> ParentNode:
  text = md.removeprefix("```\n").removesuffix("```")
  return ParentNode("pre", [
    LeafNode("code", text)
  ])

def md_to_heading_node(md: str) -> ParentNode:
  [marker, text] = md.split(maxsplit=1)
  heading_level = len(marker)
  children = process_inner_text(text)
  return ParentNode(f"h{heading_level}", children)

def md_to_ordered_list_node(md: str) -> ParentNode:
  lines = md.split("\n")
  children = []
  for line in lines:
    [_, text] = line.split(maxsplit=1)
    children.append(ParentNode("li", process_inner_text(text)))
  return ParentNode("ol", children)

def md_to_paragraph_node(md: str) -> ParentNode:
  children = process_inner_text(md)
  return ParentNode("p", children)

def md_to_quote_node(md: str) -> ParentNode:
  lines = md.split("\n")
  children = []
  for line in lines:
    line = line.lstrip(">").strip()
    children.extend(process_inner_text(line))
    children.append(LeafNode(None, "\n"))
  children.pop()
  return ParentNode("blockquote", children)

def md_to_unordered_list_node(md: str) -> ParentNode:
  children = list(
    map(
      lambda l: ParentNode("li", process_inner_text(l.split(maxsplit=1)[1])),
      md.split("\n")
    ))
  return ParentNode("ul", children)

def process_inner_text(text: str) -> list[LeafNode]:
  text_nodes = text_to_text_nodes(text)
  return list(map(lambda n: text_node_to_html_node(n), text_nodes))
