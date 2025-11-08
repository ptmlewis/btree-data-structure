# Represents a node in the B-Tree
class BTreeNode:
    def __init__(self, t, leaf=False):
        self.t = t  #Min degree
        self.keys = []  #keys
        self.children = []  #child pointers
        self.leaf = leaf 

    #traverse function
    def traverse(self):
        for i in range(len(self.keys)):
            if not self.leaf:
                self.children[i].traverse()
            print(self.keys[i], end=" ")
        if not self.leaf:
            self.children[-1].traverse()

    #search function
    def search(self, k):
        i = 0
        while i < len(self.keys) and k > self.keys[i]:
            i += 1
        if i < len(self.keys) and self.keys[i] == k:
            return self
        if self.leaf:
            return None
        return self.children[i].search(k)

    #insert function
    def insert_non_full(self, k):
        i = len(self.keys) - 1
        if self.leaf:
            self.keys.append(None)
            while i >= 0 and k < self.keys[i]:
                self.keys[i + 1] = self.keys[i]
                i -= 1
            self.keys[i + 1] = k
        else:
            while i >= 0 and k < self.keys[i]:
                i -= 1
            i += 1
            if len(self.children[i].keys) == 2 * self.t - 1:
                self.split_child(i)
                if k > self.keys[i]:
                    i += 1
            self.children[i].insert_non_full(k)

    #split child function
    def split_child(self, i):
        t = self.t
        y = self.children[i]
        z = BTreeNode(t, y.leaf)
        z.keys = y.keys[t:]
        y.keys = y.keys[:t - 1]
        if not y.leaf:
            z.children = y.children[t:]
            y.children = y.children[:t]
        self.children.insert(i + 1, z)
        self.keys.insert(i, y.keys.pop(-1))


# Wrapper for managing whole tree
class BTree:
    def __init__(self, t):
        self.root = BTreeNode(t, True)
        self.t = t

    def traverse(self):
        if self.root:
            self.root.traverse()
            print()

    def search(self, k):
        return self.root.search(k) if self.root else None

    def insert(self, k):
        root = self.root
        if len(root.keys) == 2 * self.t - 1:
            new_root = BTreeNode(self.t, False)
            new_root.children.insert(0, root)
            new_root.split_child(0)
            i = 0
            if k > new_root.keys[0]:
                i += 1
            new_root.children[i].insert_non_full(k)
            self.root = new_root
        else:
            root.insert_non_full(k)


if __name__ == "__main__":
    print("Creating B-Tree\n")
    btree = BTree(3)
    keys = [10, 20, 5, 6, 12, 30, 7, 17]

    for key in keys:
        print(f"Inserting {key}")
        btree.insert(key)

    print("\nTraversal of B-tree:")
    btree.traverse()

    search_keys = [6, 15, 17]
    for key in search_keys:
        result = btree.search(key)
        print(f"Search for {key}:", "Found" if result else "Not found")
