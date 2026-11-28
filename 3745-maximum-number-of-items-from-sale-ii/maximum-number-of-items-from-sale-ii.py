
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # Count frequency of each factor
        mx = max(factor for factor, price in items)
        freq = [0] * (mx + 1)

        for factor, price in items:
            freq[factor] += 1

        # Count how many other items each factor can unlock
        gain = [0] * (mx + 1)

        for f in range(1, mx + 1):
            for j in range(f, mx + 1, f):
                gain[f] += freq[j]
            gain[f] -= 1

        # Sort items by price
        items.sort(key=lambda x: x[1])

        min_price = items[0][1]
        ans = 0

        for factor, price in items:

            # Buying two cheapest items is better otherwise
            if price >= 2 * min_price:
                break

            # Number of copies that can give free items
            take = min(gain[factor], budget // price)

            ans += take * 2
            budget -= take * price

        # Spend remaining budget on cheapest items
        ans += budget // min_price

        return ans
