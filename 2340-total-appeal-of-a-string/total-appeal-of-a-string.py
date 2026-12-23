class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = 0
        curr = 0

        for i, ch in enumerate(s):
            curr += i - last.get(ch, -1)
            last[ch] = i
            total += curr

        return total
        