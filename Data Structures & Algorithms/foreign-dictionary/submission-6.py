class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        inDegree=defaultdict(int)
        children=defaultdict(list)
        chars=set()
        for w in words:
            for c in w:
                chars.add(c)
        for i in range(len(words)-1):
            w1=words[i]
            w2=words[i+1]
            minLen=min(len(w1), len(w2))
            if len(w1)>len(w2) and w1[:minLen]==w2[:minLen]:
                return ""
            for j in range(minLen):
                if w1[j]!=w2[j]:
                    if w2[j] not in children[w1[j]]:
                        children[w1[j]].append(w2[j])
                        inDegree[w2[j]]+=1
                    break
        q=deque()
        res=""
        for c in chars:
            if inDegree[c]==0:
                q.append(c)
        while q:
            poppedNode=q.popleft()
            res+=poppedNode
            for c in children[poppedNode]:
                inDegree[c]-=1
                if inDegree[c]==0:
                    q.append(c)
        if len(res)!=len(chars): return ""
        return res
