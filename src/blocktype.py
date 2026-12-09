import re
from enum import Enum

class BlockType(Enum):
  CODE = "code"
  HEADING = "heading"
  OLIST = "olist"
  PARAGRAPH = "paragraph"
  QUOTE = "quote"
  ULIST = "ulist"

def block_to_block_type(block: str) -> BlockType:
  lines = block.split("\n")
  if len(lines) == 1 and re.match(r"^#{1,6} .+$", block) is not None:
    return BlockType.HEADING
  if block.startswith("```\n") and block.endswith("```"):
    return BlockType.CODE

  if all_start_with(lines, ">"):
    return BlockType.QUOTE
  if all_start_with(lines, "- ") or all_start_with(lines, "* "):
    return BlockType.ULIST
  if is_ordered_list(lines):
    return BlockType.OLIST
  return BlockType.PARAGRAPH


def all_start_with(lines: list[str], startswith: str) -> bool:
  for line in lines:
    if not line.startswith(startswith):
      return False
  return True

def is_ordered_list(lines: list[str]) -> bool:
  for i in range(1, len(lines) + 1):
    if not lines[i - 1].startswith(f"{i}. "):
      return False
  return True
