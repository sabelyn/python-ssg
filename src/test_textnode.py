import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
  def test_eq(self):
    node = TextNode("This is a text node", TextType.BOLD)
    node2 = TextNode("This is a text node", TextType.BOLD)
    self.assertEqual(node, node2)

    def test_not_eq(self):
      node1 = TextNode("test", TextType.TEXT, None)
      node2 = TextNode("test1", node1.text_type)
      node3 = TextNode(node1.text, TextType.BOLD)
      node4 = TextNode(node1.text, node1.text_type, "url")
      self.assertNotEqual(node1, node2)
      self.assertNotEqual(node1, node3)
      self.assertNotEqual(node1, node4)

  def test_text_node_to_leaf_node_text(self):
    text = TextNode("some text", TextType.TEXT)
    html = text_node_to_html_node(text)
    self.assertEqual(html.tag, None)
    self.assertEqual(html.value, "some text")

  def test_text_node_to_html_node_bold(self):
    text = TextNode("some text", TextType.BOLD)
    html = text_node_to_html_node(text)
    self.assertEqual(html.tag, "strong")
    self.assertEqual(html.value, "some text")

  def test_text_node_to_html_node_code(self):
    text = TextNode("some text", TextType.CODE)
    html = text_node_to_html_node(text)
    self.assertEqual(html.tag, "code")
    self.assertEqual(html.value, "some text")

  def test_text_node_to_html_node_italic(self):
    text = TextNode("some text", TextType.ITALIC)
    html = text_node_to_html_node(text)
    self.assertEqual(html.tag, "em")
    self.assertEqual(html.value, "some text")

  def test_text_node_to_html_node_link(self):
    text = TextNode("some text", TextType.LINK, "example.com")
    html = text_node_to_html_node(text)
    self.assertEqual(html.tag, "a")
    self.assertEqual(html.value, "some text")
    self.assertEqual(html.props["href"], "example.com")

  def test_text_node_to_html_node_image(self):
    text = TextNode("some text", TextType.IMAGE, "example.com")
    html = text_node_to_html_node(text)
    self.assertEqual(html.tag, "img")
    self.assertEqual(html.value, "")
    self.assertEqual(html.props["src"], "example.com")
    self.assertEqual(html.props["alt"], "some text")


if __name__ == "__main__":
  unittest.main()
