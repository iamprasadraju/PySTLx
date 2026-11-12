import unittest

from pystlx.linear import LinkedList


class TestLinkedList(unittest.TestCase):

  # new instance for each instance
  def setUp(self):
    self.ll = LinkedList()

  def test_init(self):
    self.assertEqual(self.ll.head, None)
    self.assertEqual(self.ll.tail, None)
    self.assertEqual(self.ll.len, 0)

  # test init append and clear onlinkedlist
  def test_init_append_and_clear(self):
    self.ll.append(1)
    self.assertEqual(self.ll.head.data, 1)
    self.assertEqual(self.ll.tail.data, 1)
    self.assertEqual(self.ll.len, 1)

    self.ll.clear()
    self.assertEqual(self.ll.len, 0)

  # test multi append, build, and iter on linked list 
  def test_multi_append_and_build_and_iter(self):
    list = [value for value in range(1, 11)]
    self.ll.build(list)

    # uses special __iter__ method
    for v, d in zip(self.ll, list):
      self.assertEqual(v, d)
      
    self.assertEqual(self.ll.len, len(list))

  def test_push(self):
    # test for push on empty linked list
    value = 0
    self.ll.push(value)
    self.assertEqual(self.ll.head.data, value)
    self.assertEqual(self.ll.len, 1)
    self.ll.clear()


    # test for push on existing linked list
    list = [value for value in range(1, 11)]
    self.ll.build(list)

    value = -1
    before_len = self.ll.len

    self.ll.push(value)
    after_len = self.ll.len

    for v, d in zip(self.ll, [value] + list):
      self.assertEqual(v, d)
          
    self.assertEqual(before_len + 1, after_len)

  def test_lpop_and_rpop(self):
    list = [value for value in range(1, 11)]
    self.ll.build(list)

    # test lpop(left pop): delete first/head
    lpop_value = self.ll.head.data
    len_before_lpop = self.ll.len
    
    self.assertEqual(self.ll.lpop(), lpop_value)
    self.assertEqual(self.ll.len, len_before_lpop - 1)

    # test rpop(right pop): delete last/tail
    rpop_value = self.ll.tail.data
    print(rpop_value)
    print(self.ll)
    len_before_rpop = self.ll.len
    
    self.assertEqual(self.ll.rpop(), rpop_value)
    self.assertEqual(self.ll.len + 1, len_before_rpop - 1)
    
if __name__ == "__main__":
  unittest.main()
