class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {")" : "(", "]" : "[", "}" : "{"}

        

        for char in s:
            print(f"char: {char} hashmap: {hashmap}")
            if char in hashmap.values():
                stack.append(char)
                print(stack)
            else:
                if not stack or stack and stack.pop() != hashmap[char]:
                    return False
        return not stack