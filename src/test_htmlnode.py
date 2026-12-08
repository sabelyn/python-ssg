import unittest
from htmlnode import HtmlNode

class testHtmlNode(unittest.TestCase):
  def test_props_to_html_no_props(self):
    node_without_props = HtmlNode("p", "This is some text", props={})
    self.assertEqual(node_without_props.props_to_html(), "")

  def test_props_to_html_one_prop(self):
    node_with_one_prop = HtmlNode(props={"id": "test_id" })
    self.assertEqual(node_with_one_prop.props_to_html(), " id=\"test_id\"")

  def test_props_to_html_multi_props(self):
    node_with_multi_props = HtmlNode("p", "This is some text", props={ "class": "test", "id": "test_id" })
    self.assertEqual(node_with_multi_props.props_to_html(), " class=\"test\" id=\"test_id\"")

if __name__ == "__main__":
  unittest.main()