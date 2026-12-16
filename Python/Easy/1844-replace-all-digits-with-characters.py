# Replace All Digits with Characters

- Problem: https://leetcode.com/problems/replace-all-digits-with-characters/
- Difficulty: Easy
- Submission: https://leetcode.com/submissions/detail/2217865149/
- Topics: String

```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        a=''
        cur='a'
        for i in s:
            if i.isdigit():
                a+=chr(ord(cur)+int(i))
            else:
                cur=i
                a+=i
        return a
```
