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
  def __init__(self, root_value = None):
    self._root = GTNode(root_value) # empty init
    self.len = 1

  @property
  def root(self):
    return self._root.data if self._root else None

  # TODO: rename to add_child
  def attach(self, parent: GTNode, child: GTNode) -> None:
    if parent.first_child is None:
      parent.first_child = child
      self.len += 1
      
    else:
      current_node = parent.first_child
      while current_node.next_sibling:
        current_node = current_node.next_sibling

      current_node.next_sibling = child

  # return all childs to a node    
  def children(self, parent: GTNode) -> Tuple:
    parent_value = parent.data
    
    start_node = parent.first_child
    childs = []
    
    while start_node is not None:
      childs.append(start_node.data)
      start_node = start_node.next_sibling

    return parent_value, childs   


  def __len__(self):
    return self.len 


if __name__ == "__main__":
  t = GeneralTree('a')
  print(t.root)


  n1 = GTNode('b')
  n2 = GTNode('c')
  n3 = GTNode('d')
  n4 = GTNode('e')

  t.attach(t._root, n1)
  t.attach(t._root, n2)
  t.attach(n2, n3)
  t.attach(n2, n4)

  c = t.children(n2)
  print(c)

  root_child = t.children(t._root)
  print(root_child)

  print(t._root)
