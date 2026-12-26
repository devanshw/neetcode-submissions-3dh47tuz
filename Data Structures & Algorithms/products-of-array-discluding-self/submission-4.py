class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        a[i] is the product of everything except that element 
        keep track of prefix product - product of everything on left 
        postfix product - product of everything on right 

        build a prefix arr - [1] * n
        iterate over nums and keep running product add to ith element

        build a postfix arr - [1]*n
        do same thing in reverse iteration
        '''
        n = len(nums)
        prefix_nums = [1]*n
        prefix_product = 1
        for i in range(n-1):
            prefix_product *= nums[i]
            prefix_nums[i+1] = prefix_product

        postfix_nums = [1]*n
        postfix_product = 1
        for i in range(n-1,0,-1):
            postfix_product *= nums[i]
            postfix_nums[i-1] = postfix_product

        res = []
        for i in range(n):
            res.append(prefix_nums[i] * postfix_nums[i])
        return res

        
