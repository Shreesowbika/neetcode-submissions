class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        temp = [0] * n
        stack = [] 
        for curr_day in range(n):
            while stack and temperatures[curr_day] > temperatures[stack[-1]]:
                prev_day = stack.pop()
                temp[prev_day] = curr_day - prev_day
            stack.append(curr_day)
        return temp