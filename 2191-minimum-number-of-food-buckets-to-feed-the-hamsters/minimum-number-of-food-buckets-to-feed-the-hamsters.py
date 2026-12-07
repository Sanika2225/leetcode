
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = list(hamsters)
        count = 0

        for i in range(n):
            if buckets[i] == 'H':

                # Already has a bucket on the left
                if i > 0 and buckets[i - 1] == 'B':
                    continue

                # Place bucket on the right if possible
                if i + 1 < n and buckets[i + 1] == '.':
                    buckets[i + 1] = 'B'
                    count += 1

                # Otherwise, place bucket on the left
                elif i > 0 and buckets[i - 1] == '.':
                    buckets[i - 1] = 'B'
                    count += 1

                # No valid position
                else:
                    return -1

        return count
