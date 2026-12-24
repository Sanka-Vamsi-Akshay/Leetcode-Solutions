# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        curr = head.next
        if curr: curr.prev = head
        head.prev = None
        while curr:
            nxt = curr.next
            tmp = curr.prev
            while tmp and tmp.val > curr.val:
                tmp = tmp.prev
            if curr.prev:
                curr.prev.next = nxt
            if nxt:
                nxt.prev = curr.prev
            if tmp:
                curr.next = tmp.next
                if tmp.next:
                    tmp.next.prev = curr
                curr.prev = tmp
                tmp.next = curr
            else:
                head.prev = curr
                curr.next = head
                curr.prev = None
                head = curr
            curr = nxt
        return head