###########################
# 6.0002 Problem Set 1b: Space Change
# Name:
# Collaborators:
# Time:
# Author: charz, cdenise

#================================
# Part B: Golden Eggs
#================================

# Problem 1
def dp_make_weight(egg_weights, target_weight, memo = {}):
    """
    Find number of eggs to bring back, using the smallest number of eggs. Assumes there is
    an infinite supply of eggs of each weight, and there is always a egg of value 1.
    
    Parameters:
    egg_weights - tuple of integers, available egg weights sorted from smallest to largest value (1 = d1 < d2 < ... < dk)
    target_weight - int, amount of weight we want to find eggs to fit
    memo - dictionary, OPTIONAL parameter for memoization (you may not need to use this parameter depending on your implementation)
    
    Returns: int, smallest number of eggs needed to make target weight
    """

    # -------------------------------------------------------
    # 1. 查表 (Memoization Lookup)
    # -------------------------------------------------------
    # 逻辑：如果 target_weight 已经在笔记本(memo)里了：
    #      直接返回 memo[target_weight]
    if target_weight in memo:
        return memo[target_weight]

    # -------------------------------------------------------
    # 2. Base Cases (递归出口)
    # -------------------------------------------------------
    # 逻辑：如果 target_weight 刚好等于 0：
    #      不需要蛋了，返回 0
    if target_weight == 0:
        return 0

    # 逻辑：如果 target_weight 小于 0 (代表拿多了，超重了)：
    #      返回 无穷大 (float('inf'))，表示这条路是死胡同
    if target_weight < 0:
        return float('inf')

    # -------------------------------------------------------
    # 3. 递归决策 (Recursive Decision - The Core)
    # -------------------------------------------------------
    # 初始化 min_eggs 为无穷大 (float('inf'))，因为我们要找最小值
    min_eggs = float('inf')

    for egg in egg_weights:
    # 尝试拿这个蛋的重量egg，进入下一个状态
    # num_eggs = 1 (当前这个蛋的重量egg) + 剩下的重量需要的最少蛋
        result_from_subproblem = dp_make_weight(egg_weights, target_weight - egg, memo)
    # 注意：这里需要递归调用 dp_make_weight

    # 更新最小值
        if result_from_subproblem != float('inf'):

            # 总成本 = 1 (当前这颗蛋) + 子问题的成本
            current_total_eggs = 1 + result_from_subproblem
            min_eggs = min(min_eggs, current_total_eggs)
    # -------------------------------------------------------
    # 4. 记忆化并返回 (Memoize & Return)
    # -------------------------------------------------------
    # 把辛苦算出来的 min_eggs 记在笔记本上 (memo[target_weight])
    memo[target_weight] = min_eggs

    return min_eggs

# EXAMPLE TESTING CODE, feel free to add more if you'd like
"""
if __name__ == '__main__':
    egg_weights = (1, 5, 10, 25)
    n = 99
    print("Egg weights = (1, 5, 10, 25)")
    print("n = 99")
    print("Expected ouput: 9 (3 * 25 + 2 * 10 + 4 * 1 = 99)")
    print("Actual output:", dp_make_weight(egg_weights, n))
    print()
"""
if __name__ == '__main__':
    egg_weights = (1, 5, 10, 25)
    n = 99
    print("Egg weights = (1, 5, 10, 25)")
    print("n = 99")
    print("Expected ouput: 9 (3 * 25 + 2 * 10 + 4 * 1 = 99)")
    print("Actual output:", dp_make_weight(egg_weights, n))