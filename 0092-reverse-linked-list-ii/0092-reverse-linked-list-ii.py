class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:

        if head is None or head.next is None:
            return head

        if left == right:
            return head

        l = 0
        temp = head
        prefix = ListNode(None)

        while temp:
            l += 1
            if l == left:
                break
    
            prefix = temp
            temp = temp.next

        dummy = temp
        rev = right - left
        prev = temp
        cur = temp.next

        i = 0

        while cur and i < rev:
            nn = cur.next
            cur.next = prev
            prev = cur
            cur = nn
            i+=1
        prefix.next = prev
        dummy.next = cur

        if left == 1:
            return prefix.next
    

        return head