class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars = set()
        children = defaultdict(set)
        inDegree = defaultdict(int)
        for word in words:
            for char in word:
                chars.add(char)
        for i in range(len(words)-1):
            w1 = words[i]
            w2 = words[i+1]
            if len(w1) > len(w2) and w1[:len(w2)] == w2[:len(w2)]:
                return ""
            for j in range(min(len(w2), len(w1))):
                if w1[j] != w2[j]:
                    if w2[j] not in children[w1[j]]:
                        children[w1[j]].add(w2[j])
                        inDegree[w2[j]] += 1
                    break
        q = deque()
        res = ""
        for char in chars:
            if inDegree[char] == 0:
                q.append(char)
        while q:
            node = q.popleft()
            res += node
            for child in children[node]:
                inDegree[child] -= 1
                if inDegree[child] == 0:
                    q.append(child)
        if len(chars) != len(res):
            return ""
        return res