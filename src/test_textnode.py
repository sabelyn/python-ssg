import unittest
from textnode import TextNode, TextType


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


if __name__ == "__main__":
  unittest.main()
