import unittest
from mdparser import markdown_to_blocks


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
