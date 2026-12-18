class ListNode:
    def __init__(self, val):
        self.val = val
        self.children = {}    
        self.isWord = False
    
class PrefixTree:

    def __init__(self):
        self.root = ListNode(None)
        

    def insert(self, word: str) -> None:
        
        curr = self.root
        for char in word:
            if char in curr.children:
                curr = curr.children[char]
                continue
            new = ListNode(char)
            curr.children[char] = new
            curr = new
        curr.isWord = True

    def search(self, word: str) -> bool:
        curr = self.root
        for char in word:
            if char in curr.children:
                curr = curr.children[char]
            else:
                return False
            print(curr.val)
            print(curr.isWord)
        return True if curr.isWord else False
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            if char in curr.children:
                curr = curr.children[char]
            else:
                return False
        return True
        
        