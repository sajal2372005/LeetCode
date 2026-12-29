# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        arr = []
        curr = head
        while curr != None:
            arr.append(curr.val)
            curr = curr.next
        largest = 0
        for i in range(len(arr)-1,-1,-1):
            if largest < arr[i]:
                largest = arr[i]
            if arr[i] < largest:
                arr.pop(i)
        newest = ListNode(-1)
        new_cur = newest
        for val in arr:
            new_node = ListNode(val)
            new_node.next = None
            new_cur.next = new_node
            new_cur = new_cur.next
        return newest.next

        