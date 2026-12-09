import unittest
from textnode import TextNode, TextType
from splitnodes import split_nodes_by_delimiter, split_image_nodes, split_link_nodes, text_to_text_nodes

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

class TestSplitImageNodes(unittest.TestCase):
  def test_split_single_image(self):
    node = TextNode("Look at ![a cat](https://example.com/cat.png) here", TextType.TEXT)
    self.assertEqual(split_image_nodes([node]), [
      TextNode("Look at ", TextType.TEXT),
      TextNode("a cat", TextType.IMAGE, "https://example.com/cat.png"),
      TextNode(" here", TextType.TEXT),
    ])

  def test_split_multiple_images(self):
    node = TextNode(
      "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
      TextType.TEXT,
    )
    self.assertEqual(split_image_nodes([node]), [
      TextNode("This is text with an ", TextType.TEXT),
      TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
      TextNode(" and another ", TextType.TEXT),
      TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
    ])

  def test_image_only(self):
    node = TextNode("![alt](https://example.com/img.png)", TextType.TEXT)
    self.assertEqual(split_image_nodes([node]), [
      TextNode("alt", TextType.IMAGE, "https://example.com/img.png"),
    ])

  def test_adjacent_images(self):
    node = TextNode("![a](https://a.png)![b](https://b.png)", TextType.TEXT)
    self.assertEqual(split_image_nodes([node]), [
      TextNode("a", TextType.IMAGE, "https://a.png"),
      TextNode("b", TextType.IMAGE, "https://b.png"),
    ])

  def test_same_image_twice(self):
    node = TextNode("![a](https://a.png) and ![a](https://a.png)", TextType.TEXT)
    self.assertEqual(split_image_nodes([node]), [
      TextNode("a", TextType.IMAGE, "https://a.png"),
      TextNode(" and ", TextType.TEXT),
      TextNode("a", TextType.IMAGE, "https://a.png"),
    ])

  def test_no_images_returns_node_unchanged(self):
    node = TextNode("Just plain text", TextType.TEXT)
    self.assertEqual(split_image_nodes([node]), [node])

  def test_links_are_left_alone(self):
    node = TextNode("A [link](https://example.com) here", TextType.TEXT)
    self.assertEqual(split_image_nodes([node]), [node])

  def test_non_text_nodes_are_not_split(self):
    node = TextNode("![a](https://a.png)", TextType.BOLD)
    self.assertEqual(split_image_nodes([node]), [node])

  def test_multiple_input_nodes(self):
    nodes = [
      TextNode("first ![a](https://a.png)", TextType.TEXT),
      TextNode("bold", TextType.BOLD),
      TextNode("plain", TextType.TEXT),
      TextNode("![b](https://b.png) last", TextType.TEXT),
    ]
    self.assertEqual(split_image_nodes(nodes), [
      TextNode("first ", TextType.TEXT),
      TextNode("a", TextType.IMAGE, "https://a.png"),
      TextNode("bold", TextType.BOLD),
      TextNode("plain", TextType.TEXT),
      TextNode("b", TextType.IMAGE, "https://b.png"),
      TextNode(" last", TextType.TEXT),
    ])

  def test_empty_list(self):
    self.assertEqual(split_image_nodes([]), [])


class TestSplitLinkNodes(unittest.TestCase):
  def test_split_single_link(self):
    node = TextNode("Go [to boot dev](https://www.boot.dev) now", TextType.TEXT)
    self.assertEqual(split_link_nodes([node]), [
      TextNode("Go ", TextType.TEXT),
      TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
      TextNode(" now", TextType.TEXT),
    ])

  def test_split_multiple_links(self):
    node = TextNode(
      "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
      TextType.TEXT,
    )
    self.assertEqual(split_link_nodes([node]), [
      TextNode("This is text with a link ", TextType.TEXT),
      TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
      TextNode(" and ", TextType.TEXT),
      TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
    ])

  def test_link_only(self):
    node = TextNode("[home](https://example.com)", TextType.TEXT)
    self.assertEqual(split_link_nodes([node]), [
      TextNode("home", TextType.LINK, "https://example.com"),
    ])

  def test_adjacent_links(self):
    node = TextNode("[a](https://a.com)[b](https://b.com)", TextType.TEXT)
    self.assertEqual(split_link_nodes([node]), [
      TextNode("a", TextType.LINK, "https://a.com"),
      TextNode("b", TextType.LINK, "https://b.com"),
    ])

  def test_no_links_returns_node_unchanged(self):
    node = TextNode("Just plain text", TextType.TEXT)
    self.assertEqual(split_link_nodes([node]), [node])

  def test_images_are_left_alone(self):
    node = TextNode("An ![image](https://example.com/img.png) here", TextType.TEXT)
    self.assertEqual(split_link_nodes([node]), [node])

  def test_link_and_image_mixed(self):
    node = TextNode("![img](https://i.png) then [link](https://l.com)", TextType.TEXT)
    self.assertEqual(split_link_nodes([node]), [
      TextNode("![img](https://i.png) then ", TextType.TEXT),
      TextNode("link", TextType.LINK, "https://l.com"),
    ])

  def test_non_text_nodes_are_not_split(self):
    node = TextNode("[a](https://a.com)", TextType.ITALIC)
    self.assertEqual(split_link_nodes([node]), [node])

  def test_multiple_input_nodes(self):
    nodes = [
      TextNode("[a](https://a.com) first", TextType.TEXT),
      TextNode("code", TextType.CODE),
      TextNode("last [b](https://b.com)", TextType.TEXT),
    ]
    self.assertEqual(split_link_nodes(nodes), [
      TextNode("a", TextType.LINK, "https://a.com"),
      TextNode(" first", TextType.TEXT),
      TextNode("code", TextType.CODE),
      TextNode("last ", TextType.TEXT),
      TextNode("b", TextType.LINK, "https://b.com"),
    ])

  def test_empty_list(self):
    self.assertEqual(split_link_nodes([]), [])


class TestTextToTextNodes(unittest.TestCase):
  def test_all_inline_types(self):
    text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
    self.assertListEqual(text_to_text_nodes(text), [
      TextNode("This is ", TextType.TEXT),
      TextNode("text", TextType.BOLD),
      TextNode(" with an ", TextType.TEXT),
      TextNode("italic", TextType.ITALIC),
      TextNode(" word and a ", TextType.TEXT),
      TextNode("code block", TextType.CODE),
      TextNode(" and an ", TextType.TEXT),
      TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
      TextNode(" and a ", TextType.TEXT),
      TextNode("link", TextType.LINK, "https://boot.dev"),
    ])

  def test_plain_text(self):
    self.assertListEqual(text_to_text_nodes("Just plain text"), [
      TextNode("Just plain text", TextType.TEXT),
    ])

  def test_empty_string(self):
    self.assertListEqual(text_to_text_nodes(""), [])

  def test_single_bold(self):
    self.assertListEqual(text_to_text_nodes("**bold**"), [
      TextNode("bold", TextType.BOLD),
    ])

  def test_single_italic(self):
    self.assertListEqual(text_to_text_nodes("_italic_"), [
      TextNode("italic", TextType.ITALIC),
    ])

  def test_single_code(self):
    self.assertListEqual(text_to_text_nodes("`code`"), [
      TextNode("code", TextType.CODE),
    ])

  def test_single_image(self):
    self.assertListEqual(text_to_text_nodes("![alt](https://example.com/a.png)"), [
      TextNode("alt", TextType.IMAGE, "https://example.com/a.png"),
    ])

  def test_single_link(self):
    self.assertListEqual(text_to_text_nodes("[home](https://example.com)"), [
      TextNode("home", TextType.LINK, "https://example.com"),
    ])

  def test_bold_and_italic_adjacent(self):
    self.assertListEqual(text_to_text_nodes("**bold**_italic_"), [
      TextNode("bold", TextType.BOLD),
      TextNode("italic", TextType.ITALIC),
    ])

  def test_delimiters_inside_code_are_literal(self):
    self.assertListEqual(text_to_text_nodes("Run `my_var **x**` now"), [
      TextNode("Run ", TextType.TEXT),
      TextNode("my_var **x**", TextType.CODE),
      TextNode(" now", TextType.TEXT),
    ])

  def test_underscores_in_url_are_not_italic(self):
    self.assertListEqual(text_to_text_nodes("See [docs](https://example.com/some_page_here) _now_"), [
      TextNode("See ", TextType.TEXT),
      TextNode("docs", TextType.LINK, "https://example.com/some_page_here"),
      TextNode(" ", TextType.TEXT),
      TextNode("now", TextType.ITALIC),
    ])

  def test_image_and_link_kept_distinct(self):
    self.assertListEqual(text_to_text_nodes("![pic](https://p.png)[site](https://s.com)"), [
      TextNode("pic", TextType.IMAGE, "https://p.png"),
      TextNode("site", TextType.LINK, "https://s.com"),
    ])

  def test_unmatched_delimiter_raises(self):
    with self.assertRaises(Exception):
      text_to_text_nodes("This **never closes")


if __name__ == "__main__":
  unittest.main()
