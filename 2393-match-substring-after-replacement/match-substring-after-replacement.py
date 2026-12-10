class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = set()

        for old, new in mappings:
            allowed.add((old, new))

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                if sub[j] == s[i + j]:
                    continue

                if (sub[j], s[i + j]) not in allowed:
                    break
            else:
                return True

        return False