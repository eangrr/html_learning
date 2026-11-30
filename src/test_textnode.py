import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_repr(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        self.assertEqual(repr(node), "TextNode(This is a text node, italic, None)")
    def test_repr2(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(repr(node), "TextNode(This is a text node, bold, None)")
    def test_repr3(self):
        node = TextNode("This is a text node", TextType.CODE)
        self.assertEqual(repr(node), "TextNode(This is a text node, code, None)")
    def test_repr4(self):
        node = TextNode("This is a text node", TextType.LINK, "https://example.com")
        self.assertEqual(repr(node), "TextNode(This is a text node, link, https://example.com)")

    def test_repr_with_url(self):
        node = TextNode("This is a link", TextType.LINK, "https://example.com")
        self.assertEqual(repr(node), "TextNode(This is a link, link, https://example.com)")
    def test_repr_with_image_url(self):
        node = TextNode("This is an image", TextType.IMAGE, "https://example.com/image.png")
        self.assertEqual(repr(node), "TextNode(This is an image, image, https://example.com/image.png)")
    def test_repr_with_code(self):
            node = TextNode("print('Hello, World!')", TextType.CODE)
            self.assertEqual(repr(node), "TextNode(print('Hello, World!'), code, None)")

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")   

    def test_bold(self):
        node = TextNode("This is a bold text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold text node")


if __name__ == "__main__":
    unittest.main()