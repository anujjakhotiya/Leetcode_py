class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        wealth=0
        for row in accounts:
            m = sum(row)
            wealth= max(wealth,m)
        return wealth