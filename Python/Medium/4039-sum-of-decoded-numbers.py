# Sum of Decoded Numbers

- Problem: https://leetcode.com/problems/sum-of-decoded-numbers/
- Difficulty: Medium
- Submission: https://leetcode.com/submissions/detail/2124772129/
- Topics: Array, Math, Simulation

```python
class Solution:
    def sumDecoded(self, nums: list[int]) -> int:
        mod=1000000007
        ans=0
        p=[]
        for num in nums:
            width=num%10
            d=num//10
            divisor=10**(len(str(d))-width)
            x=d//divisor
            y=d%divisor
            ans=(ans+pow(x,y,mod))%mod
        return ans

10
```
