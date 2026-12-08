from textnode import TextNode, TextType

def main():
  tn = TextNode("Hi, I'm Link", TextType.LINK, "https://link.link")
  print(tn)

if __name__ == "__main__":
  main()
