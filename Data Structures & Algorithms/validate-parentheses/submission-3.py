class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        store = {'}' : '{', ')': '(', ']' : '['}


        for c in s:
            # close

            if c in store:
                # starting close or no match
                if not stack or stack[-1] != store[c]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        return not stack