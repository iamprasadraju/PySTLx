import unittest

from pystlx.containers.sequence import LinkedList


class TestLinkedList(unittest.TestCase):
  # new instance for each instance
  def setUp(self):
    self.ll = LinkedList()
    self.list = [value for value in range(1, 11)]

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
    self.ll.build(self.list)

    # uses special __iter__ method
    for v, d in zip(self.ll, self.list):
      self.assertEqual(v, d)
      
    self.assertEqual(self.ll.head.data, self.list[0])
    self.assertEqual(self.ll.tail.data, self.list[-1])
    self.assertEqual(self.ll.len, len(self.list))
    
  def test_push(self):
    # test for push on empty linked list
    value = 0
    self.ll.push(value)
    self.assertEqual(self.ll.head.data, value)
    self.assertEqual(self.ll.tail.data, value)
    self.assertEqual(self.ll.len, 1)
    self.ll.clear()

    # test for push on existing linked list
    self.ll.build(self.list)

    value = -1
    len_before_push = self.ll.len

    self.ll.push(value)
    len_after_push = self.ll.len

    for v, d in zip(self.ll, [value] + self.list):
      self.assertEqual(v, d)
      
    self.assertEqual(len_before_push + 1, len_after_push)
    self.assertEqual(self.ll.head.data, value)
    self.assertEqual(self.ll.tail.data, self.list[-1])
    


  def test_lpop_and_rpop(self):
    self.ll.build(self.list)

    # test lpop(left pop): delete first/head
    lpop_value = self.ll.head.data
    len_before_lpop = self.ll.len
    lpop_removed_value = self.ll.lpop()
    len_after_lpop = self.ll.len
    
    self.assertEqual(lpop_removed_value, lpop_value)
    self.assertEqual(len_before_lpop, len_after_lpop + 1)

    self.assertEqual(self.ll.head.data, self.list[1])
    self.assertEqual(self.ll.tail.data, self.list[-1])


    # test rpop(right pop): delete last/tail
    rpop_value = self.ll.tail.data
    len_before_rpop = self.ll.len
    rpop_removed_value = self.ll.rpop()
    len_after_rpop = self.ll.len
    
    self.assertEqual(rpop_removed_value, rpop_value)
    self.assertEqual(len_before_rpop, len_after_rpop + 1)

    self.assertEqual(self.ll.head.data, self.list[1])
    self.assertEqual(self.ll.tail.data, self.list[-2])

     
if __name__ == "__main__":
  unittest.main()
