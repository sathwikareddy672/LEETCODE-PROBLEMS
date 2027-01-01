# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow=head
        fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        current=slow
        prev=None
        while current:
            new_node=current.next
            current.next=prev
            prev=current
            current=new_node
        first=head
        second=prev
        maximum=0
        while first and second:
            maximum=max(first.val+second.val,maximum)
            first=first.next
            second=second.next
        return maximum
