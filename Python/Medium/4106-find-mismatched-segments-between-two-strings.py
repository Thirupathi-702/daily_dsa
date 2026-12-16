# Find Mismatched Segments Between Two Strings

- Problem: https://leetcode.com/problems/find-mismatched-segments-between-two-strings/
- Difficulty: Medium
- Submission: https://leetcode.com/submissions/detail/2192499567/
- Topics: String

```python
class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        ans=[]
        j=0
        i=0
        n=len(s1)
        while i<n:
            if s1[i]==s2[i]:
                if j!=i:
                    res=[s1[j:i],s2[j:i]]
                    ans.append(res)
                j=i+1
            i+=1
        if j!=i:
            res=[s1[j:n],s2[j:n]]
            ans.append(res)
            
        return ans
```
