class Solution:
    def dailyTemperatures(self, temps: list[int]) -> list[int]:
        return_list = [0] * len(temps)
        stack = [0]
        for i, temp in enumerate(temps):
            while(stack and temps[stack[-1]]<temp):
                lastTemp = stack.pop()
                return_list[lastTemp] = i - lastTemp
            stack.append(i)
        return return_list
                    

def main():
    sol = Solution()
    print(sol.dailyTemperatures([73,74,75,71,69,72,76,73]))

if __name__ == "__main__":
    main()