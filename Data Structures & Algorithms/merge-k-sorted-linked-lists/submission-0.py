# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        h = []
        counter = 0 

        for l in lists:
            if l is not None:
                h.append( (l.val, counter, l) )
                counter +=1

        heapq.heapify(h)

        dummyNode = ListNode(0)
        d = dummyNode

        while h:
            _ , _ , currentNode = heapq.heappop(h)
    
            d.next = currentNode
            d = d.next

            if currentNode.next is None:
                continue
             

            heapq.heappush(h, (currentNode.next.val, counter, currentNode.next) )

            counter += 1
            

        return dummyNode.next


        