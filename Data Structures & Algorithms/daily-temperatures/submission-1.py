class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        res = []
        stack = []

        for i in range(len(temperatures)-1,-1,-1):

            #pop till we have <= value in stack
            while stack and stack[-1][0] <= temperatures[i]:
                stack.pop()
            
            if not stack:
                res.append(0)
            
            else:
                res.append(stack[-1][1] - i)
            

            stack.append((temperatures[i],i))

        return res[::-1]


'''
how many days before a warmer temp appears in future, if no day in future is warmer use 0 
find the next greater val's index and use the distance between them as result
temperatures = [30,38,30,36,35,40,28]
res = [1,4,1,2,1,0,0]

we need indx of elements so put value pairs in stack (temp[i], i)
start backwards as we need to keep track of elements on right greater than
iterate temp backwards
stack = [] 
res = [] 

if not stack, nothing on right is greater or there is nothing on right then result is 0
after every result getting we add the element seen to stack 

stack = [28]
at 40, traverse while stack and keep poping till we find greater than or end of stack 

stack = [40]
at 35, keep greater element and use at res 

stack = [35,40]
at 36, pop 35 use 40 then add 36 

stack = [36, 40]
'''
        