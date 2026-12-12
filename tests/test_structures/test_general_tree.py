import unittest

from pystlx.structures.tree import GeneralTree


class TestGeneralTree(unittest.TestCase):
  def setUp(self):
    self.tree = GeneralTree("a")

  def test_init(self):
    self.assertEqual(self.tree.root_node.data, "a")

  # multiple node for same node
  def test_add_child_to_root_node(self):
    self.tree.add_child(self.tree.root_node, "b")
    self.assertEqual(self.tree.root_node.first_child.data, "b")

    self.tree.add_child(self.tree.root_node, "c")
    self.tree.add_child(self.tree.root_node, "d")
    children = [child.data for child in self.tree.children(self.tree.root_node)]
    self.assertEqual(children, ["b", "c", "d"])

    
if __name__ == "__main__":
  unittest.main()
    
