class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for ch in tokens:

            if ch == "+":
                first = stack.pop()
                second = stack.pop()
                stack.append(first+second)
            elif ch == "-":
                first = stack.pop()
                second = stack.pop()
                stack.append(second-first)
            elif ch == "*":
                first = stack.pop()
                second = stack.pop()
                stack.append(second*first)
            elif ch == "/":
                first = stack.pop()
                second = stack.pop()
                stack.append(int(second/first))
            else:
                stack.append(int(ch))
            
        return stack[0]
            
            
        

'''
tokens = ["1","2","+","3","*","4","-"]
we need the last two visisted chars so STACK

tokens = [1,2,+,3,*,4,-]
stack = []
traverse the arr 
if we see a number add to stack 
    stack = [1,2]
if we see a + 
    pop two times from stack, do the operation and add the result into stack 
    stack = [3]
stack = [3,3]
at *, stack [] add res stack[9]
stack [9,4]
add res [5]
once traversed full arr return stack[0]
'''