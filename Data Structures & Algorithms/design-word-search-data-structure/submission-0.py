class Node:

    def __init__(self, character: str):
        self.character = character
        self.endWord = False
        self.children = defaultdict(str)

class WordDictionary:

    def __init__(self):
        self.root = Node(None)

    def addWord(self, word: str) -> None:

        node = self.root

        for c in word:
            if c not in node.children:
                node.children[c] = Node(c)
            node = node.children[c]
        
        node.endWord = True

        return None
        
    def search(self, word: str) -> bool:


        def dfs(index, node):
            for i in range(index, len(word)):
                char = word[i]
                if char == ".":
                    for child in node.children.values():
                        if dfs(i + 1, child):
                            return True
                    return False
                if char not in node.children:
                    return False
                node = node.children[char]
                
            return node.endWord

        return dfs(0, self.root)
            


        
