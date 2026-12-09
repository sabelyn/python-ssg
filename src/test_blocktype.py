import unittest
from blocktype import BlockType, block_to_block_type, all_start_with, is_ordered_list


class TestAllStartWith(unittest.TestCase):
  def test_all_start_with_true(self):
    self.assertTrue(all_start_with(["> a", "> b", ">c"], ">"))

  def test_all_start_with_false(self):
    self.assertFalse(all_start_with(["> a", "b", "> c"], ">"))

  def test_all_start_with_single_line(self):
    self.assertTrue(all_start_with(["- item"], "- "))

  def test_all_start_with_empty_list(self):
    self.assertTrue(all_start_with([], "- "))


class TestIsOrderedList(unittest.TestCase):
  def test_ordered_list(self):
    self.assertTrue(is_ordered_list(["1. a", "2. b", "3. c"]))

  def test_does_not_start_at_one(self):
    self.assertFalse(is_ordered_list(["2. a", "3. b"]))

  def test_skips_number(self):
    self.assertFalse(is_ordered_list(["1. a", "3. b"]))

  def test_missing_space(self):
    self.assertFalse(is_ordered_list(["1.a", "2.b"]))

  def test_double_digits(self):
    lines = [f"{i}. item" for i in range(1, 12)]
    self.assertTrue(is_ordered_list(lines))


class TestBlockToBlockType(unittest.TestCase):
  def test_heading_levels(self):
    for i in range(1, 7):
      self.assertEqual(block_to_block_type("#" * i + " Heading"), BlockType.HEADING)

  def test_heading_too_many_hashes(self):
    self.assertEqual(block_to_block_type("####### Heading"), BlockType.PARAGRAPH)

  def test_heading_no_space(self):
    self.assertEqual(block_to_block_type("#Heading"), BlockType.PARAGRAPH)

  def test_heading_no_text(self):
    self.assertEqual(block_to_block_type("# "), BlockType.PARAGRAPH)

  def test_heading_multiline_is_paragraph(self):
    self.assertEqual(block_to_block_type("# Heading\nmore text"), BlockType.PARAGRAPH)

  def test_code(self):
    self.assertEqual(block_to_block_type("```\nprint('hi')\n```"), BlockType.CODE)

  def test_code_unclosed(self):
    self.assertEqual(block_to_block_type("```\nprint('hi')"), BlockType.PARAGRAPH)

  def test_code_no_newline_after_fence(self):
    self.assertEqual(block_to_block_type("```print('hi')```"), BlockType.PARAGRAPH)

  def test_quote(self):
    self.assertEqual(block_to_block_type("> line one\n> line two"), BlockType.QUOTE)

  def test_quote_without_space(self):
    self.assertEqual(block_to_block_type(">line one\n>line two"), BlockType.QUOTE)

  def test_quote_missing_marker(self):
    self.assertEqual(block_to_block_type("> line one\nline two"), BlockType.PARAGRAPH)

  def test_ulist_dash(self):
    self.assertEqual(block_to_block_type("- one\n- two\n- three"), BlockType.ULIST)

  def test_ulist_star(self):
    self.assertEqual(block_to_block_type("* one\n* two"), BlockType.ULIST)

  def test_ulist_mixed_markers_is_paragraph(self):
    self.assertEqual(block_to_block_type("- one\n* two"), BlockType.PARAGRAPH)

  def test_ulist_missing_space(self):
    self.assertEqual(block_to_block_type("-one\n-two"), BlockType.PARAGRAPH)

  def test_olist(self):
    self.assertEqual(block_to_block_type("1. one\n2. two\n3. three"), BlockType.OLIST)

  def test_olist_out_of_order(self):
    self.assertEqual(block_to_block_type("1. one\n3. two"), BlockType.PARAGRAPH)

  def test_paragraph(self):
    self.assertEqual(
      block_to_block_type("Just a normal paragraph\nwith two lines."),
      BlockType.PARAGRAPH,
    )


if __name__ == "__main__":
  unittest.main()
