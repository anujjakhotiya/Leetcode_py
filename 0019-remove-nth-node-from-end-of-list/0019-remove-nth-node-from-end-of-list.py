# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def count(self, head: ListNode | None) -> int:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        return length
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        c = self.count(head)
        pos = c - n
        if pos == 0:
            return head.next if head else None
        i = 0
        prev = None
        temp = head
        while i < pos and temp:
            prev = temp
            temp = temp.next
            i += 1
        if prev and temp:
            prev.next = temp.next
        return head