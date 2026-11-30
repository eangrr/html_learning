
class HTMLNode:
    def __init__(self, 
                 tag: str | None=None, 
                 value: str | None=None, 
                 children: list | None=None, 
                 props: dict | None=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props 

    def to_html(self) -> str:
        raise NotImplementedError("to_html method not implemented")

    def props_to_html(self) -> str:
        if self.props is None:
            return ""
        props_html = ""
        for prop in self.props:
            props_html += f' {prop}="{self.props[prop]}"'
        return props_html
    
    def __repr__(self):
        return f"HTMLNode(tag={self.tag}\nvalue={self.value}\nchildren={self.children}\nprops={self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict | None=None):
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("LeafNode must have a value to convert to HTML.")
        
        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode(tag={self.tag}\nvalue={self.value}\nprops={self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag: str | None, children: list, props: dict | None=None):
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("ParentNode must have a tag to convert to HTML.")

        if self.children is None:
            raise ValueError("ParentNode must have children to convert to HTML.")
        
        children_html = ""
        for child in self.children:
            children_html += child.to_html()
        
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"

    def __repr__(self):
        return f"ParentNode(tag={self.tag}\nchildren={self.children}\nprops={self.props})"
    