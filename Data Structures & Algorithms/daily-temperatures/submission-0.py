class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        res = []
        for i in range(len(temperatures)):
            nextGreaterIdx = 0 
            for j in range(i+1,len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    nextGreaterIdx = j-i
                    break 
            res.append(nextGreaterIdx)
            
        return res


'''
how many days before a warmer temp appears in future, if no day in future is warmer use 0 
find the next greater val's index and use the distance between them as result
temperatures = [30,38,30,36,35,40,28]
res = [1,4,1,2,1,0,0]

temperatures = [30,20,21,12,38,30,36,35,40,28]


'''
        