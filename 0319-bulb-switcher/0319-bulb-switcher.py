class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n == 0:
            return 0
        else:
            pointer = 1
            tracker = 3
            res = 0
            while pointer <= n:
                pointer += tracker
                tracker += 2
                res += 1
            return res