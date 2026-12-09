from typing import Any

class GTNode:
  def __init__(self, data = None):
    self.data = data
    self.first_child = None
    self.next_sibling = None

  def __repr__(self) -> str:
      lines = [str(self.data)]

      def display(node, prefix=""):
        child = node.first_child

        while child is not None:
          is_last = child.next_sibling is None

          connector = "└── " if is_last else "├── "
          lines.append(prefix + connector + str(child.data))

          extension = "    " if is_last else "│   "
          display(child, prefix + extension)

          child = child.next_sibling

      display(self)
      return "\n".join(lines)



class GeneralTree:
  def __init__(self, root_value):
    self._root = GTNode(root_value)
    self.len = 1
    self.size = 1

  @property
  def root(self) ->  Any:
    return self._root.data if self._root else None

  
  # TODO: add support for list (add mutiple childs)
  def add_child(self, parent: GTNode, child: GTNode) -> None:

    # cheack wheather it has first child node
    # if it has, node added as sibling, if not, added as child node.
    # this is the part, where i understand memory layout of tree, and how online diagrams fools us.
    if parent.first_child is None:
      
      parent.first_child = child
      self.len += 1
      
    else:
      current_node = parent.first_child
      while current_node.next_sibling:
        current_node = current_node.next_sibling

      current_node.next_sibling = child

  # return all childs to a node    
  def children(self, parent: GTNode) -> tuple[Any, list[Any]]:
    children = []
    node = parent.first_child
    
    while node is not None:
      children.append(node.data)
      node = node.next_sibling

    return parent.data, children

  # =====================
  #     Search
  # =====================

  def find(self, data): # O(n)
    node = self._root

    # fix: search all nodes instead of first child nodes
    while node is not None:
      # print(node.data) 
      if node.data == data:
        return True
      node = node.first_child

    return None
       
  @property
  def is_empty(self) -> bool:
    return True if self._root.data is None else False

  def __len__(self) -> int:
    return self.len# if it has node added as sibling, if not added as no 


if __name__ == "__main__":
  t = GeneralTree('a')
  print(t.is_empty)


  n1 = GTNode('b')
  n2 = GTNode('c')
  n3 = GTNode('d')
  n4 = GTNode('e')

  t.add_child(t._root, n1)
  t.add_child(t._root, n2)
  t.add_child(n2, n3)
  t.add_child(n2, n4)

  c = t.children(n2)
  print(c)

  root_child = t.children(t._root)
  print(root_child)

  print(t._root)


  print(t.find("e"))
