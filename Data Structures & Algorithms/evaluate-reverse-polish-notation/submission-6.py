class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if t not in {'+', '-', '*', '/'}:
                stack.append(int(t))
            else:
                e2, e1 = stack.pop(), stack.pop()

                if t == '+':
                    stack.append(e1 + e2)
                elif t == '-':
                    stack.append(e1 - e2)
                elif t == '*':
                    stack.append(e1 * e2)
                else:
                    stack.append(int(e1/e2))
        return stack[-1]


