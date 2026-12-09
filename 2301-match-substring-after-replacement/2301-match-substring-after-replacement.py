class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        """

        get all same length possible substrings then we can check if we can form same substring in s using matching
        """

        n = len(s)
        m = len(sub)

        seen = set()

        for a,b in mappings:
            seen.add((a,b))

        possible=[]

        for i in range(n-m+1):
            possible.append(s[i:i+m])
        
        # print(possible)
        for p in possible:
            count = 0
            for i,c in enumerate(p):
                if p[i] == sub[i]:
                    continue
                
                if (sub[i],p[i]) in seen:
                    continue
                count+=1
                break
            
            if count == 0:
                return True
            
        
        return False
                