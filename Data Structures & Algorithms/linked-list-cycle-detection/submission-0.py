# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # have one pointer incrementing by one
        # have another pointer incrementing by 2
        # if there is a cycle then eventually the faster pointer will catch the slow one
        # can check for that by basically incrementing both and then checking if they equal
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
