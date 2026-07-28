class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 0:
            return 0
        l = 0
        r = 0
        len_max = 0
        char_set = set()
        while r < len(s):
            if(s[r] not in char_set):
                char_set.add(s[r])
                r+= 1
                if(len_max<r-l):
                    len_max = r-l
            else:
                char_set.remove(s[l])
                l+= 1
                
        return len_max

def main():
    sol = Solution()
    print(sol.lengthOfLongestSubstring("pwwkew"))

if __name__ == "__main__":
    main()