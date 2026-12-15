# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        if (head == None):
            return head
        def recur(ListNode1, ListNode2):
            if (ListNode2.next == None):
                ListNode2.next = ListNode1
                return ListNode2
            nextNode = ListNode2.next
            ListNode2.next = ListNode1
            
            return recur(ListNode2, nextNode)

        return recur(None, head)
    
            
        
