#!/usr/bin/env python3

from networkx import predecessor
from mpmath import sec
class Node:
  def __init__(self, data):
    self.data = data
    self.next_node = None


class LinkedList:
  def __init__(self):
    self.head = None
    self.tail = None
    self.len = 0

  # O(1) with tail, without O(n) 
  def append(self, data):
    new_node = Node(data)
    if self.head == None:
      self.head = new_node
      self.tail = self.head
      self.len += 1 
      return

    self.tail.next_node = new_node
    self.tail = new_node
    self.len += 1
    return

  # O(n), no rebuild, if O(1) index = 0  or index = len 
  def insertat(self, data, index):
    if self.len < index:
      raise IndexError("Index out of bound")

    if index == 0:
      self.push(data)
      return
    
    insert_node = Node(data)
    # get just before node to index node (we can't look backwards) 
    # start with head as base node
    predecessor = self.head    
    for _ in range(index - 1): 
      predecessor = predecessor.next_node

    tmp_node = predecessor.next_node
    predecessor.next_node = insert_node
    insert_node.next_node = tmp_node
    self.len += 1

  # O(1) insert at first(head)
  def push(self, data):
    new_node = Node(data)
    if self.head is None:
      self.head = new_node
      self.tail = self.head
      sefl.len = 1
      return

    temp_node = self.head
    self.head = new_node
    new_node.next_node = temp_node
    self.len += 1
    return 

  """
   - rpop: right pop (delete last node)
   - O(n) delete last: must need traverse to second last
  """
  def rpop(self):
    if self.len == 0:
      return #TODO: custom exception/error

    # if llist len = 1
    if self.len == 1:
      removed_node = self.head
      self.head = None
      self.tail = None
      self.len = 0
      return removed_node.dara
    
    second_last_node = self.head 
    for _ in range(self.len - 2):
      second_last_node = second_last_node.next_node

    removed_node = second_last_node.next_node
    second_last_node.next_node = None
    self.tail = second_last_node
    self.len -= 1 
    return removed_node.data

  """
    - lpop: left pop (delete first node/head)
    - O(1) 
  """
  def lpop(self):  
    if self.len == 0:
      return #TODO: custom exception/error

    if self.len == 1:
      target_node =  self.head
      self.head = None
      self.tail = None
      self.len = 0
      return removed_node.data

    target_node = self.head
    self.head = self.head.next_node
    self.tail = self.head
    self.len -= 1
    return target_node.data


  # O(n) to delete at index (we need both predecessor and successor)
  def deleteat(self, index):
    if index == 0:
      self.lpop()
      return
    elif index == self.len:
      self.rpop()
      return

    predecessor = self.head
    for _ in range(index - 1):
      predecessor = predecessor.next_node

    target_node = predecessor.next_node
    successor = target_node.next_node

    predecessor.next_node = successor
    self.len -= 1
     
    return target_node.data
  
  def __str__(self):
    ll_rep = str(self.head.data) # first node
    start = self.head.next_node # next node
    
    while(start != None):
      ll_rep += f" -> {start.data}"
      start = start.next_node
    return ll_rep
  
if __name__ == "__main__":
  ll = LinkedList()
  for i in range(1, 11):
    ll.append(i)

  print(ll)
  print("len:", ll.len)

  print("op: InsertAt")
  ll.insertat(0, 0)
  print(ll)
  print("len", ll.len, "\n")

  print("op: push")
  ll.push(-1)
  print(ll)
  print("len", ll.len, "\n")

  print("op: left pop")
  rm_node = ll.lpop()
  print(ll)
  print("len", ll.len)
  print("removed node", rm_node, "\n")

  print("op: right pop")
  rm_n = ll.rpop()
  print(ll)
  print("len", ll.len)
  print("removed node", rm_n, "\n")

  print("op: DeleteAt")
  r_n = ll.deleteat(3)
  print(ll)
  print("len", ll.len)
  print("removed node", r_n)
  

