
class Node:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = Node()
            curr = curr.children[char]

        curr.is_end = True
        

    def search(self, word: str) -> bool:
        curr = self.root
        for idx, char in enumerate(word):
            if char == '.':
                truths = []
                for child in curr.children:
                    nwd = WordDictionary()
                    nwd.root = curr.children[child]
                    truths.append(nwd.search(word[idx + 1:]))

                return any(truths)
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return curr.is_end
        
