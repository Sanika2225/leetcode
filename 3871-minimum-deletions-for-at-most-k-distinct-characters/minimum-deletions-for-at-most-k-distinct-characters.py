class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        counts = sorted(freq.values())

        deletions = 0
        extra = len(counts) - k

        for i in range(extra):
            deletions += counts[i]

        return deletions
        
        