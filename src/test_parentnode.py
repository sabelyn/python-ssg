import unittest
from leafnode import LeafNode
from parentnode import ParentNode

class TestParentNode(unittest.TestCase):
  def test_to_html_with_children(self):
    child_node = LeafNode("span", "child")
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


  def test_to_html_with_grandchildren(self):
    grandchild_node = LeafNode("b", "grandchild")
    child_node = ParentNode("span", [grandchild_node])
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(
        parent_node.to_html(),
        "<div><span><b>grandchild</b></span></div>",
    )

  def test_to_html_with_multiple_children(self):
    child1 = LeafNode("h1", "Hello")
    child2 = LeafNode("h2", "World")
    parent = ParentNode("div", [child1, child2])
    self.assertEqual(parent.to_html(),
                     "<div><h1>Hello</h1><h2>World</h2></div>"
    )

  def test_to_html_with_props(self):
    child = LeafNode(None, "text")
    parent = ParentNode("p", [child], { "class": "parent" })
    self.assertEqual(parent.to_html(), "<p class=\"parent\">text</p>")

if __name__ == "__main__":
  unittest.main()
