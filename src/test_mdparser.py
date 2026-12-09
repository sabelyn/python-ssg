import unittest
from textnode import TextNode, TextType
from mdparser import markdown_to_blocks, text_to_text_nodes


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


class TestMarkdownToBlocks(unittest.TestCase):
  def test_multiple_blocks(self):
    md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
    self.assertListEqual(markdown_to_blocks(md), [
      "This is **bolded** paragraph",
      "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
      "- This is a list\n- with items",
    ])

  def test_extra_blank_lines_and_whitespace(self):
    md = "  # Heading  \n\n\n\n   Paragraph text   \n\n\n"
    self.assertListEqual(markdown_to_blocks(md), [
      "# Heading",
      "Paragraph text",
    ])

  def test_empty_string(self):
    self.assertListEqual(markdown_to_blocks(""), [])


if __name__ == "__main__":
  unittest.main()
