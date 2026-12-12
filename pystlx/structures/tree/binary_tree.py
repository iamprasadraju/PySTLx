from typing import Any


class BTNode:
  def __init__(self, data):
    self.data = data
    self.left_child = None
    self.right_child = None

class BinaryTree:
  def __init__(self, root_value : Any) -> None:
    self.root_node = BTNode(root_value)
    self.height = 0
    self.size = 1

  def add_node(self, node: Any | BTNode) -> None:
    if not isinstance(node, BTNode): node = BTNode(node)
    first_empty_node = next_available()
    first_empty_node = node
    self.size += 1


  # ==========================    
  #        Traversal
  # ==========================

  # logic to find last empty node (leaf node)
  def next_available(self) -> BTNode:
    node = self.root
    pass

  # ==========================    
  #        Search
  # ==========================
           
    
  @property
  def root(self) -> Any:     
    return self.root_node.data 
  
  def __len__(self) -> int:
    return self.len
  
if __name__ == "__main__":
  import string
  
  b = BinaryTree("a")
  print(b.root)

  n1 = BTNode('b')
  n2 = BTNode('c')
  
  for c in string.ascii_lowercase:
    b.add_node(c)

  
  
