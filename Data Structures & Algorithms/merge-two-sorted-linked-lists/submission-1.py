# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return None
        if not list1:
            return list2
        if not list2:
            return list1
        # [1, 2, 5], [1, 3, 4]
        # compare the current node elements; add the lesser one to output list.
        # advance to the next element. continue until you reach the end of either list
        # append the remaining elements of the list that still has larger elements
        # return output
        # DS needed: Optional[ListNode] for output list
        dummy = ListNode() # use this to return at the end (basically represents head and then head.next would be the start of merged list)
        node = dummy # use this to reorder list in place
        while list1 and list2:
            if not list1.val > list2.val:
                node.next = list1
                list1 = list1.next
            else:
                node.next = list2
                list2 = list2.next
            node = node.next
        if list1:
            node.next = list1
        else:
            node.next = list2
        
        return dummy.next
        