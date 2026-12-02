# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """

        if not root:
            return "null"

        tree = []
        dq = deque([root])
        tree.append( str(root.val) )

        while dq:
            currentNode = dq.popleft()
            
            if currentNode.left:
                tree.append( str(currentNode.left.val) )
                dq.append(currentNode.left)
            else:
                tree.append("null")
            
            if currentNode.right:
                tree.append( str(currentNode.right.val) )
                dq.append(currentNode.right)
            else:
                tree.append("null")

        serialized_string = ",".join(tree)

        return serialized_string
        

    def deserialize(self, data):
        """Decodes your encoded data to tree
        
        :type data: str
        :rtype: TreeNode
        """

        values = data.split(",")

        if values[0] == "null":
            return None

        root = TreeNode( int(values[0]) )
        pointer = 1
        dq = deque([root])

        while pointer < len(values):
            currentNode = dq.popleft()
            
            if values[pointer] != "null":
                leftNode = TreeNode( int(values[pointer]) )
                currentNode.left = leftNode
                dq.append(leftNode)

            pointer += 1
            
            if values[pointer] != "null":
                rightNode = TreeNode( int(values[pointer]) )
                currentNode.right = rightNode
                dq.append(rightNode)

            pointer += 1


        return root
        
        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))