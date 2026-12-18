class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_word = True

    def search(self, word):
        node = self._find_node(word)
        return node is not None and node.is_word

    def starts_with(self, prefix):
        return self._find_node(prefix) is not None

    def _find_node(self, text):
        node = self.root

        for char in text:
            if char not in node.children:
                return None
            node = node.children[char]

        return node


trie = Trie()
trie.insert("apple")
print(trie.search("apple"))       # True
print(trie.search("app"))         # False
print(trie.starts_with("app"))    # True