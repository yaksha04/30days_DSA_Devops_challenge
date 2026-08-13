def is_balanced_parentheses(s):
    count = 0
    
    for char in s:
        if char == '(':
            count += 1
        elif char == ')':
            count -= 1
            if count < 0:
                return False  # More closing than opening
    
    return count == 0

# Example usage
print(is_balanced_parentheses("((()))"))   # True
print(is_balanced_parentheses("(()"))      # False
print(is_balanced_parentheses(")("))       # False
