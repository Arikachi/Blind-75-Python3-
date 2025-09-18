# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        temp = 1
        current = head
        next = current.next

        while next != None:
            current = next
            next = current.next

        last = current
        current = head
        next = current.next

        if current == last:
            head = None
            return head
        
        while temp < n+1:
            if current == last:
                head = head.next
                return head
            while next != last and next != None:
                current = next
                next = current.next
            last = current
            current = head
            next = current.next
            temp += 1

        if last.next != None and last.next.next != None:
            last.next = last.next.next
        else:
            last.next = None
        
        return head