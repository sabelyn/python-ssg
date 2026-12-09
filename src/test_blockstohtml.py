import unittest
from blockstohtml import (
  md_to_code_node,
  md_to_heading_node,
  md_to_ordered_list_node,
  md_to_paragraph_node,
  md_to_quote_node,
  md_to_unordered_list_node,
  process_inner_text,
)


class TestProcessInnerText(unittest.TestCase):
  def test_plain_text(self):
    nodes = process_inner_text("just text")
    self.assertEqual(len(nodes), 1)
    self.assertEqual(nodes[0].to_html(), "just text")

  def test_inline_formatting(self):
    nodes = process_inner_text("a **bold** and _italic_ with `code`")
    self.assertEqual(
      "".join(n.to_html() for n in nodes),
      "a <strong>bold</strong> and <em>italic</em> with <code>code</code>",
    )

  def test_link(self):
    nodes = process_inner_text("see [docs](https://example.com)")
    self.assertEqual(
      "".join(n.to_html() for n in nodes),
      'see <a href="https://example.com">docs</a>',
    )


class TestMdToCodeNode(unittest.TestCase):
  def test_code_block(self):
    node = md_to_code_node("```\nprint('hi')\n```")
    self.assertEqual(node.to_html(), "<pre><code>print('hi')\n</code></pre>")

  def test_code_block_keeps_leading_characters(self):
    # Content starting with a backtick or newline must not be stripped
    node = md_to_code_node("```\n`x` is code\n```")
    self.assertEqual(node.to_html(), "<pre><code>`x` is code\n</code></pre>")

  def test_code_block_does_not_parse_inline_markdown(self):
    node = md_to_code_node("```\nthis is **not** bold\n```")
    self.assertEqual(node.to_html(), "<pre><code>this is **not** bold\n</code></pre>")


class TestMdToHeadingNode(unittest.TestCase):
  def test_h1(self):
    self.assertEqual(md_to_heading_node("# Title").to_html(), "<h1>Title</h1>")

  def test_h6(self):
    self.assertEqual(md_to_heading_node("###### Small").to_html(), "<h6>Small</h6>")

  def test_multi_word_heading(self):
    self.assertEqual(
      md_to_heading_node("## A longer heading").to_html(),
      "<h2>A longer heading</h2>",
    )

  def test_heading_with_inline_formatting(self):
    self.assertEqual(
      md_to_heading_node("### Some **bold** text").to_html(),
      "<h3>Some <strong>bold</strong> text</h3>",
    )


class TestMdToOrderedListNode(unittest.TestCase):
  def test_single_word_items(self):
    node = md_to_ordered_list_node("1. one\n2. two\n3. three")
    self.assertEqual(node.to_html(), "<ol><li>one</li><li>two</li><li>three</li></ol>")

  def test_multi_word_items(self):
    node = md_to_ordered_list_node("1. first item\n2. second item")
    self.assertEqual(
      node.to_html(),
      "<ol><li>first item</li><li>second item</li></ol>",
    )

  def test_items_with_inline_formatting(self):
    node = md_to_ordered_list_node("1. a _fancy_ item\n2. plain")
    self.assertEqual(
      node.to_html(),
      "<ol><li>a <em>fancy</em> item</li><li>plain</li></ol>",
    )


class TestMdToParagraphNode(unittest.TestCase):
  def test_plain_paragraph(self):
    self.assertEqual(
      md_to_paragraph_node("Hello world").to_html(),
      "<p>Hello world</p>",
    )

  def test_paragraph_with_inline_formatting(self):
    self.assertEqual(
      md_to_paragraph_node("This is **bold** and `code`").to_html(),
      "<p>This is <strong>bold</strong> and <code>code</code></p>",
    )


class TestMdToQuoteNode(unittest.TestCase):
  def test_single_line(self):
    self.assertEqual(
      md_to_quote_node("> To be or not to be").to_html(),
      "<blockquote>To be or not to be</blockquote>",
    )

  def test_multi_line_joined_with_newline(self):
    self.assertEqual(
      md_to_quote_node("> first line\n> second line").to_html(),
      "<blockquote>first line\nsecond line</blockquote>",
    )

  def test_inline_formatting(self):
    self.assertEqual(
      md_to_quote_node("> a **bold** quote").to_html(),
      "<blockquote>a <strong>bold</strong> quote</blockquote>",
    )


class TestMdToUnorderedListNode(unittest.TestCase):
  def test_dash_items(self):
    node = md_to_unordered_list_node("- apples\n- pears")
    self.assertEqual(node.to_html(), "<ul><li>apples</li><li>pears</li></ul>")

  def test_star_items(self):
    node = md_to_unordered_list_node("* apples\n* pears")
    self.assertEqual(node.to_html(), "<ul><li>apples</li><li>pears</li></ul>")

  def test_item_text_starting_with_marker_chars_is_kept(self):
    node = md_to_unordered_list_node("- -5 degrees\n- *starred*")
    self.assertEqual(
      node.to_html(),
      "<ul><li>-5 degrees</li><li>*starred*</li></ul>",
    )

  def test_items_with_inline_formatting(self):
    node = md_to_unordered_list_node("- a **bold** item\n- a [link](/x)")
    self.assertEqual(
      node.to_html(),
      '<ul><li>a <strong>bold</strong> item</li><li>a <a href="/x">link</a></li></ul>',
    )


if __name__ == "__main__":
  unittest.main()
