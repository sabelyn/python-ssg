from textnode import TextNode, TextType

def main():
  tn = TextNode("Hi, I'm Link", TextType.Link, "https://link.link")
  print(tn)

if __name__ == "__main__":
  main()
