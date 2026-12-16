# Max Consecutive Ones III

- Problem: https://leetcode.com/problems/max-consecutive-ones-iii/
- Difficulty: Medium
- Submission: https://leetcode.com/submissions/detail/2213722559/
- Topics: Array, Binary Search, Sliding Window, Prefix Sum

```python
class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        i=0
        j=0
        n=len(nums)
        maxi=0
        z=0
        while j<n:
            if nums[j]==0:
                z+=1
            while z>k:
                if nums[i]==0:
                    z-=1
                i+=1
            maxi=max(maxi,j-i+1)
            j+=1
        return maxi
```
