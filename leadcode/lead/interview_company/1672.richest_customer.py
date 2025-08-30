
def maximumWealth(accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        ans=0
        for n in accounts:
            ans=max(ans,sum(n))
        return ans
#print(maximumWealth([[1,2,3],[3,2,1]]))
#print(maximumWealth([[1,5],[7,3],[3,5]]))
print(maximumWealth([[2,8,7],[7,1,3],[1,9,5]]))


def maximumWealth(accounts):
      wealth=0
      for i in accounts:
            total=sum(i)
            wealth=max(total,wealth)
      return wealth
print(maximumWealth([[2,8,7],[7,1,3],[1,9,5]]))

