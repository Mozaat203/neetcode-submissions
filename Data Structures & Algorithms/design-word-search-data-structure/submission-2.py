class TrieNode:
    def __init__(self):
        self.children = {}
        self.endWord = False
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        current = self.root
        for c in word:
            if c not in current.children:
                current.children[c] = TrieNode()

            current = current.children[c]
        current.endWord = True

    def search(self, word: str) -> bool:
        def dfs(node, index):
            if index == len(word):
                return node.endWord

            c = word[index]
            if c == ".":
                for child in node.children.values():
                    if dfs(child, index + 1):
                        return True
                return False

            if c not in node.children:
                return False
            return dfs(node.children[c], index + 1)

        return dfs(self.root, 0)
