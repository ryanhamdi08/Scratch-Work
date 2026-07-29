class Solution:
    def romanToInt(self, s: str) -> int:
        if not s:
            return 0

        my_dict = {"I":1, "V":5, "X":10, "L":50, "C":100, "D":500, "M":1000}
        total = 0
        for i in range(len(s)-1):
            current_value = my_dict[s[i]]
            next_value = my_dict[s[i+1]]
            if next_value <= current_value:
                total += current_value
            else:
                total -= current_value
        return total + my_dict[s[-1]]

def main():
    sol = Solution()
    print(sol.romanToInt("MCMXCIV"))

if __name__ == "__main__":
    main()