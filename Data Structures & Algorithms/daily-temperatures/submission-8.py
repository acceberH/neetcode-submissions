class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        [30,38,30,36]
         0  1  2   3

        '''
        stack = [] #stack = [1,2]
        ans = [0]*len(temperatures)#[1,0,0]
        for i in range(len(temperatures)):
            temp = temperatures[i]  
            while stack:
                prev = stack[-1]
                prev_temp = temperatures[prev]
                if temp <= prev_temp: 
                #if temperatures[prev]>temperatures[i]
                    break
                stack.pop()
                ans[prev] = i-prev #  if stack:ans[i] = i-stack[-1]
            stack.append(i)
        return ans

