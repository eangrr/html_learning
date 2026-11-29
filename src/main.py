from textnode import TextNode, TextType


def main():
    node1 = TextNode(
        "This is some anchor text", 
        TextType.LINK_TEXT, 
        "https://example.com"
    )
    
    print(node1)

main()