# First Matching Character From Both Ends

- Problem: https://leetcode.com/problems/first-matching-character-from-both-ends/
- Difficulty: Easy
- Submission: https://leetcode.com/submissions/detail/2209444751/
- Topics: Two Pointers, String

```python
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        j=len(s)-1
        while i<=j:
            if s[i]==s[j]:
                return i
            i+=1
            j-=1
        return -1
```
