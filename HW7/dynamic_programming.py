import math

def change(amount, coins):
    """
    Compute the minimum number of coins needed to make up the given amount using the tabulation method.
    
    Parameters:
        amount (int): The target amount of money.
        coins (list): A list of coin denominations (integers).
        
    Returns:
        int: The minimum number of coins required to form the given amount. If no solution exists, returns math.inf.
    """
    dp = [math.inf] * (amount + 1)
    dp[0] = 0
    
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0 and dp[i - coin] != math.inf:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount]


def giveChange(amount, coins):
    """
    Compute both the minimum number of coins needed and the actual coins used to make up the given amount.
    Uses the tabulation method.
    
    Parameters:
        amount (int): The target amount of money.
        coins (list): A list of coin denominations (integers).
        
    Returns:
        list: A two-element list [min_coins, coins_used] where:
              - min_coins (int) is the minimum number of coins required to form the given amount, or math.inf if not possible.
              - coins_used (list) is a list of coins that sum up to the given amount in an optimal solution.
                If no solution exists, it returns an empty list.
    """
    dp = [math.inf] * (amount + 1)
    dp[0] = 0
    last_coin = [None] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0 and dp[i - coin] != math.inf and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin

    if dp[amount] == math.inf:
        return [math.inf, []]
    
    coin_list = []
    current_amount = amount
    while current_amount > 0:
        coin_used = last_coin[current_amount]
        coin_list.append(coin_used)
        current_amount -= coin_used

    return [dp[amount], coin_list]


if __name__ == "__main__":
    print(change(48, [1, 5, 10, 25, 50]))         
    print(giveChange(48, [1, 5, 10, 25, 50]))       
    print(change(48, [1, 7, 24, 42]))             
    print(giveChange(48, [1, 7, 24, 42]))            
    print(change(35, [1, 3, 16, 30, 50]))          
    print(giveChange(35, [1, 3, 16, 30, 50]))        
    print(change(6, [4, 5, 9]))                    
    print(giveChange(6, [4, 5, 9]))                  
