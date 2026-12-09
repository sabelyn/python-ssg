import unittest
from textnode import TextNode, TextType
from splittextnodes import split_nodes_by_delimiter

class TestSplitNodesByDelimiter(unittest.TestCase):
  def test_split_code(self):
    node = TextNode("This is text with a `code block` word", TextType.TEXT)
    new_nodes = split_nodes_by_delimiter([node], "`", TextType.CODE)
    self.assertEqual(new_nodes, [
      TextNode("This is text with a ", TextType.TEXT),
      TextNode("code block", TextType.CODE),
      TextNode(" word", TextType.TEXT),
    ])

  def test_split_bold(self):
    node = TextNode("This is **bold** text", TextType.TEXT)
    new_nodes = split_nodes_by_delimiter([node], "**", TextType.BOLD)
    self.assertEqual(new_nodes, [
      TextNode("This is ", TextType.TEXT),
      TextNode("bold", TextType.BOLD),
      TextNode(" text", TextType.TEXT),
    ])

  def test_split_italic(self):
    node = TextNode("This is _italic_ text", TextType.TEXT)
    new_nodes = split_nodes_by_delimiter([node], "_", TextType.ITALIC)
    self.assertEqual(new_nodes, [
      TextNode("This is ", TextType.TEXT),
      TextNode("italic", TextType.ITALIC),
      TextNode(" text", TextType.TEXT),
    ])

  def test_split_multiple_delimited_sections(self):
    node = TextNode("One **two** three **four** five", TextType.TEXT)
    new_nodes = split_nodes_by_delimiter([node], "**", TextType.BOLD)
    self.assertEqual(new_nodes, [
      TextNode("One ", TextType.TEXT),
      TextNode("two", TextType.BOLD),
      TextNode(" three ", TextType.TEXT),
      TextNode("four", TextType.BOLD),
      TextNode(" five", TextType.TEXT),
    ])

  def test_no_delimiter_returns_node_unchanged(self):
    node = TextNode("Just plain text", TextType.TEXT)
    new_nodes = split_nodes_by_delimiter([node], "**", TextType.BOLD)
    self.assertEqual(new_nodes, [node])

  def test_non_text_nodes_are_not_split(self):
    node = TextNode("already **bold**", TextType.BOLD)
    new_nodes = split_nodes_by_delimiter([node], "**", TextType.BOLD)
    self.assertEqual(new_nodes, [node])

  def test_multiple_input_nodes(self):
    nodes = [
      TextNode("first `code`", TextType.TEXT),
      TextNode("a link", TextType.LINK, "example.com"),
      TextNode("`more` code", TextType.TEXT),
    ]
    new_nodes = split_nodes_by_delimiter(nodes, "`", TextType.CODE)
    self.assertEqual(new_nodes, [
      TextNode("first ", TextType.TEXT),
      TextNode("code", TextType.CODE),
      TextNode("a link", TextType.LINK, "example.com"),
      TextNode("more", TextType.CODE),
      TextNode(" code", TextType.TEXT),
    ])

  def test_unmatched_delimiter_raises(self):
    node = TextNode("This has an **unclosed delimiter", TextType.TEXT)
    with self.assertRaises(Exception):
      split_nodes_by_delimiter([node], "**", TextType.BOLD)

  def test_empty_list(self):
    self.assertEqual(split_nodes_by_delimiter([], "**", TextType.BOLD), [])

if __name__ == "__main__":
  unittest.main()
