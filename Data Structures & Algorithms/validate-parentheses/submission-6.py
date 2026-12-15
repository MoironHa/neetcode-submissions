class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {")" : "(", "]" : "[", "}" : "{"}

        

        for char in s:
            if char in hashmap.values():
                stack.append(char)
                continue
            if not stack or stack and stack.pop() != hashmap[char]:
                return False
        return not stack