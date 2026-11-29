class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        max_f = max(f for f, _ in items)
        freq = [0] * (max_f + 1)
        min_price = items[0][1]

        for f, price in items:
            freq[f] += 1
            if price < min_price:
                min_price = price

        # multiples_ge[f] = count of items with factor divisible by f (including f)
        multiples_ge = [0] * (max_f + 1)
        for f in range(1, max_f + 1):
            total = 0
            for m in range(f, max_f + 1, f):
                total += freq[m]
            multiples_ge[f] = total

        # Collect value-2 batches: first `gain` copies of an item each yield +2 copies
        # Only worthwhile if price < 2 * min_price (otherwise 2 * min_price buys 2 items cheaper)
        boosted: list[tuple[int, int]] = []
        cap_2x = 2 * min_price
        for f, price in items:
            gain = multiples_ge[f] - 1
            if gain > 0 and price < cap_2x:
                boosted.append((price, gain))

        boosted.sort(key=lambda x: x[0])

        ans = 0
        for price, gain in boosted:
            if budget < price:
                break
            take = min(gain, budget // price)
            ans += 2 * take
            budget -= take * price
            if take < gain:
                break

        ans += budget // min_price
        return ans