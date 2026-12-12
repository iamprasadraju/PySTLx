from typing import Any, Iterator

class GTNode:
  def __init__(self, data = None):
    self.data = data
    self.first_child = None
    self.next_sibling = None

  def __repr__(self):
    return str(self.data)

class GeneralTree:
  def __init__(self, root_value):
    self.root = GTNode(root_value)
    self.height = 0
    self.size = 1
 
  # TODO: add support for list (add mutiple childs)
  def add_child(self, parent: GTNode, child: Any | GTNode) -> None:
    if not isinstance(child, GTNode): child = GTNode(child)

    # cheack wheather it has first child node
    # if it has, node added as sibling, if not, added as child node.
    # this is the part, where i understand memory layout of tree, and how online diagrams fools us.
    if parent.first_child is None:
      parent.first_child = child
      self.height += 1
      self.size += 1
    else:
      current_node = parent.first_child
      while current_node.next_sibling:
        current_node = current_node.next_sibling

      current_node.next_sibling = child
      self.size += 1

  # ========================
  #       Traversal
  # ========================

  # return all childs to a node    
  def children(self, parent: GTNode) -> Iterator[GTNode]:
    node = parent.first_child
    
    while node is not None:
      yield node
      node = node.next_sibling

  # ======================
  #        Search
  # ======================

  # TODO: optimize -> remove recursive limit (for now, i don't know how)
  #
  # this is recursive dfs approach (brute force)
  # limitation: python recursion limit
  def find(self, data) -> GTNode | None: # O(n)
    def search(node: GTNode) -> GTNode | None:
      if node.data == data:
        return node
      
      for child in self.children(node):
        result = search(child)
        if result is not None:
          return result

      return None
    return search(self.root)
       
  @property
  def is_empty(self) -> bool:
    return True if self._root.data is None else False

  @property
  def root_value(self) ->  Any:
    return self.root.data if self.root else None

  def __len__(self) -> int:
    return self.size

  def view_tree(self, node: GTNode) -> str:
    lines = [str(node)]

    def display(node, prefix=""):
      child = node.first_child

      while child is not None:
        is_last = child.next_sibling is None

        connector = "└── " if is_last else "├── "
        lines.append(prefix + connector + str(child.data))

        extension = "    " if is_last else "│   "
        display(child, prefix + extension)

        child = child.next_sibling

    display(node)
    return "\n".join(lines)

  def __str__(self):
    return self.view_tree(self.root)
    
  
if __name__ == "__main__":
  t = GeneralTree('a')
  # print(t.is_empty)


  n1 = GTNode('b')
  n2 = GTNode('c')
  n3 = GTNode('d')
  n4 = GTNode('e')

  t.add_child(t.root, n1)
  t.add_child(t.root, n2)
  t.add_child(n2, n3)
  t.add_child(n2, n4)

  c = t.children(n2)
  print(type(c))

  e = t.root_value
  print(e)
  
  i = [child for child in t.children(n2)]
  print(i)

  c = t.find("c")
  print(t)

  print(t.size)
  print(t.height)
