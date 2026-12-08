class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        closing = {")": "(", "}": "{", "]": "["}

        for let in s:
            if let in closing:
                if not stack or stack.pop() != closing[let]:
                    return False
            else:
                stack.append(let)

        return not stack