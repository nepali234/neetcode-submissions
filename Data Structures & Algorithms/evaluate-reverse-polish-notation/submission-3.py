class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:

            if t == '+':
                # plus
                e1, e2 = stack.pop(), stack.pop()
                stack.append(e1 + e2)
            elif t == '-':
                #minus
                e1, e2 = stack.pop(), stack.pop()
                stack.append(e2 - e1)
            elif t == '*':
                #minus
                 e1, e2 = stack.pop(), stack.pop()
                 stack.append(e1 * e2)
            elif t == '/':
                #divide
                 e1, e2 = stack.pop(), stack.pop()
                 stack.append(int(e2/e1))
            else:
                stack.append(int(t))
        return stack.pop()
