class Node:
  def __init__(self, data):
    self.data = data
    self.child = None
    self.sibling = None

class GeneralTree:
  def __init__(self, root):
    self._root = Node(root)
    self.len = 1

  @property
  def root(self):
    return self._root.data if self._root else None
  
  def __len__(self):
    return self.len    

  


if __name__ == "__main__":
  pass
