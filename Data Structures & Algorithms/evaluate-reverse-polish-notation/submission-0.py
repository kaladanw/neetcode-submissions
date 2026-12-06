class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # put integers into the stack as I encounter them
        # when I encounter an operator, pop two elements off the stack and save them as variable 1 and 2
        # result = var1 operator var 2
        # push result
        # when we get to end of tokens, there should only be one element in the stack, return that element as output

        stack =[]
        for t in tokens:
            if t == '+':
                result = stack.pop() + stack.pop()
                stack.append(result)
            elif t == '*':
                result = stack.pop() * stack.pop()
                stack.append(result)
            elif t == '-':
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif t == '/':
                a, b = stack.pop(), stack.pop()
                stack.append(int(b/a))
            else:
                stack.append(int(t))
        return stack[0]