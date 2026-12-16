# Fruit Into Baskets

- Problem: https://leetcode.com/problems/fruit-into-baskets/
- Difficulty: Medium
- Submission: https://leetcode.com/submissions/detail/2218702868/
- Topics: Array, Hash Table, Sliding Window

```python
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        d={}
        maxi=0
        i=0
        for j in range(len(fruits)):
            d[fruits[j]]=d.get(fruits[j],0)+1
            
            if len(d)>2:
                d[fruits[i]]-=1
                if d[fruits[i]]==0:
                    del d[fruits[i]]
                i+=1
                
            if len(d)<=2:
                maxi=max(maxi,j-i+1)
            
        return maxi
```
