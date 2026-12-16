# Removing Minimum and Maximum From Array

- Problem: https://leetcode.com/problems/removing-minimum-and-maximum-from-array/
- Difficulty: Medium
- Submission: https://leetcode.com/submissions/detail/2127047793/
- Topics: Array, Greedy

```python
class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        n=len(nums)-1
        mini=0
        maxi=0
        for i in range(n+1):
            if nums[i]>nums[maxi]:
                maxi=i
            if nums[i]<nums[mini]:
                mini=i
        near_min=min(mini,n-mini)
        near_max=min(maxi,n-maxi)
        
        r=n
        if mini>maxi:
            r=min(mini,n-maxi)
        else:
            r=min(maxi,n-mini)
        return min(r,near_min+near_max+1)+1
```
