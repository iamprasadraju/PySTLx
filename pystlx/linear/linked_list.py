#!/usr/bin/env python3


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

  # O(n), no rebuild
  def insertat(self, data, index):
    if self.len < index:
      raise IndexError("Index out of bound")
    
    insert_node = Node(data)
    index_node = self.head # start with head as base node

    # TODO: handle insert at index 0 (head) - push(data)
    
    # get just before node to index node (we can't look backwards) 
    for _ in range(index - 1): 
      index_node = index_node.next_node

    tmp_node = index_node.next_node
    index_node.next_node = insert_node
    insert_node.next_node = tmp_node
    self.len += 1

  def push(self, data): pass # insertat first(head)
  def lpop(self): pass # delete last
  def fpop(self): pass # delete first
  def deleteat(self, index): pass
  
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
  print(ll.len)

  ll.insertat(9, 1)
  print(ll)
  print(ll.len)
