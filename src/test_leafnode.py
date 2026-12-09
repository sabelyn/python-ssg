import unittest
from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
  def test_leaf_to_html_p(self):
    node = LeafNode("p", "Hello, world!")
    self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

  def test_leaf_to_html_a(self):
    node = LeafNode("a", "some link", props={"href": "https://example.com" })
    self.assertEqual(node.to_html(), "<a href=\"https://example.com\">some link</a>")

  def test_leaf_to_html_text(self):
    node = LeafNode(None, "some text")
    self.assertEqual(node.to_html(), "some text")


if __name__ == "__main__":
  unittest.main()
