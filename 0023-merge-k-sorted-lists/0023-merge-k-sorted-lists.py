# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        result = ListNode(0)
        tail = result
        heaper = [] #automatically initializes min heap

        for node in lists: #append the first node from each list to heap
            if node: #if list is not empty
                heapq.heappush(heaper,(node.val, id(node) ,node))
        
        while heaper:
            curr_val , curr_id , curr_node = heapq.heappop(heaper)
            tail.next = curr_node
            tail = tail.next
            if curr_node.next:
                heapq.heappush(heaper,(curr_node.next.val, id(curr_node.next), curr_node.next))
        
        return result.next


        




