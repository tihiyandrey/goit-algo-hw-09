from __future__ import annotations
from typing import Dict, List
import timeit

COINS: List[int] = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    if amount < 0:
        raise ValueError("amount має бути >= 0")

    result: Dict[int, int] = {}
    remaining = amount

    for coin in coins:
        if remaining == 0:
            break
        cnt, remaining = divmod(remaining, coin)
        if cnt:
            result[coin] = cnt

    return result

def find_min_coins(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    if amount < 0:
        raise ValueError("amount має бути >= 0")
    if amount == 0:
        return {}

    INF = 10**9
    dp = [INF] * (amount + 1)
    dp[0] = 0

    parent = [-1] * (amount + 1)

    for x in range(1, amount + 1):
        for coin in coins:
            if coin <= x and dp[x - coin] + 1 < dp[x]:
                dp[x] = dp[x - coin] + 1
                parent[x] = coin

    if dp[amount] == INF:
        return {}

    res: Dict[int, int] = {}
    cur = amount
    while cur > 0:
        coin = parent[cur]
        if coin == -1:
            return {}
        res[coin] = res.get(coin, 0) + 1
        cur -= coin

    return res

def _total_coins(solution: Dict[int, int]) -> int:
    return sum(solution.values())

def benchmark(amounts: List[int], repeats: int = 2000) -> None:
    for amount in amounts:
        t_greedy = timeit.timeit(lambda: find_coins_greedy(amount), number=repeats) / repeats
        t_dp = timeit.timeit(lambda: find_min_coins(amount), number=repeats) / repeats

        greedy_sol = find_coins_greedy(amount)
        dp_sol = find_min_coins(amount)

        print(f"\nСума: {amount}")
        print(f"  greedy: {t_greedy:.8f} sec | coins={_total_coins(greedy_sol)} | {greedy_sol}")
        print(f"  dp    : {t_dp:.8f} sec | coins={_total_coins(dp_sol)} | {dp_sol}")

if __name__ == "__main__":
    amount = 113
    print("Greedy 113:", find_coins_greedy(amount))
    print("DP 113    :", find_min_coins(amount))
    benchmark([113, 1000, 10_000, 50_000], repeats=500)
