# Maximum Number of Balloons

- Problem: https://leetcode.com/problems/maximum-number-of-balloons/
- Difficulty: Easy
- Submission: https://leetcode.com/submissions/detail/2156686132/
- Topics: Hash Table, String, Counting

```python
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d={'b':0,'a':0,'l':0,'o':0,'n':0}
        for i in range(len(text)):
            if text[i] in d:
                d[text[i]]=d.get(text[i],0)+1
        for i,j in d.items():
            if (i=='o' and j>1) or (j>1  and i=='l'):
                d[i]=j//2
            elif (i=='o' and j<2) or (j<2  and i=='l'):
                d[i]=0
        ans=d['l']
        for i,j in d.items():
            ans=min(ans,j)
        return ans
```
