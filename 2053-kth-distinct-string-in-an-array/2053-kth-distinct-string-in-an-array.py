class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        cnt = {}
        for s in arr:
            cnt[s] = cnt.get(s, 0) + 1
        for s in arr:
            if cnt[s] == 1:
                k -= 1
                if not k:
                    return s
        return ""