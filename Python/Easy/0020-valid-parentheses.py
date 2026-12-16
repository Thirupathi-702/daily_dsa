# Valid Parentheses

- Problem: https://leetcode.com/problems/valid-parentheses/
- Difficulty: Easy
- Submission: https://leetcode.com/submissions/detail/2159199464/
- Topics: String, Stack, Bracket Sequences

```python
class Solution:
    def isValid(self, s: str) -> bool:
        a=[]
        for i in range(len(s)):
            if a:
                if a[-1]=='(' and s[i]==')':
                    a.pop()
                elif a[-1]=='[' and s[i]==']':
                    a.pop()
                elif a[-1]=='{' and s[i]=='}':
                    a.pop()
                else:
                    a.append(s[i])
            else:
                a.append(s[i])
        return len(a)==0
```
