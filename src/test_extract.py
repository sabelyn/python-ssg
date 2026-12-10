import unittest
from extract import extract_markdown_images, extract_markdown_links, extract_title


class TestExtractMarkdownImages(unittest.TestCase):
  def test_single_image(self):
    matches = extract_markdown_images(
      "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
    )
    self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

  def test_multiple_images(self):
    matches = extract_markdown_images(
      "![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
    )
    self.assertListEqual(
      [
        ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
        ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
      ],
      matches,
    )

  def test_no_images(self):
    self.assertListEqual([], extract_markdown_images("Just some plain text"))

  def test_empty_string(self):
    self.assertListEqual([], extract_markdown_images(""))

  def test_empty_alt_text(self):
    matches = extract_markdown_images("![](https://example.com/img.png)")
    self.assertListEqual([("", "https://example.com/img.png")], matches)

  def test_ignores_plain_links(self):
    matches = extract_markdown_images("A [link](https://example.com) only")
    self.assertListEqual([], matches)

  def test_mixed_images_and_links(self):
    matches = extract_markdown_images(
      "A [link](https://example.com) and an ![image](https://example.com/img.png)"
    )
    self.assertListEqual([("image", "https://example.com/img.png")], matches)


class TestExtractMarkdownLinks(unittest.TestCase):
  def test_single_link(self):
    matches = extract_markdown_links(
      "This is text with a link [to boot dev](https://www.boot.dev)"
    )
    self.assertListEqual([("to boot dev", "https://www.boot.dev")], matches)

  def test_multiple_links(self):
    matches = extract_markdown_links(
      "[to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
    )
    self.assertListEqual(
      [
        ("to boot dev", "https://www.boot.dev"),
        ("to youtube", "https://www.youtube.com/@bootdotdev"),
      ],
      matches,
    )

  def test_no_links(self):
    self.assertListEqual([], extract_markdown_links("Just some plain text"))

  def test_empty_string(self):
    self.assertListEqual([], extract_markdown_links(""))

  def test_brackets_without_url_are_not_links(self):
    self.assertListEqual([], extract_markdown_links("Some [bracketed] text (and parens)"))

  def test_ignores_images(self):
    matches = extract_markdown_links("An ![image](https://example.com/img.png) only")
    self.assertListEqual([], matches)

  def test_mixed_images_and_links(self):
    matches = extract_markdown_links(
      "A [link](https://example.com) and an ![image](https://example.com/img.png)"
    )
    self.assertListEqual([("link", "https://example.com")], matches)


class TestExtractTitle(unittest.TestCase):
  def test_simple_title(self):
    self.assertEqual("Hello", extract_title("# Hello"))

  def test_title_followed_by_content(self):
    md = "# My Page\n\nSome paragraph text.\n\n## A subheading"
    self.assertEqual("My Page", extract_title(md))

  def test_no_h1_raises(self):
    with self.assertRaises(Exception):
      extract_title("Just a paragraph with no heading")

  def test_h2_is_not_a_title(self):
    with self.assertRaises(Exception):
      extract_title("## Not a title")


if __name__ == "__main__":
  unittest.main()
