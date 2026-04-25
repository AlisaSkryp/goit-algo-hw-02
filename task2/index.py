from collections import deque

def is_palindrome(input_string):
    cleaned_string = "".join(input_string.lower().split())
    char_deque = deque(cleaned_string)
    
    while len(char_deque) > 1:
        first_char = char_deque.popleft()
        last_char = char_deque.pop()
        
        if first_char != last_char:
            return False
            
    return True

test_strings = [
    "Я несу гусеня",
    "Python",
    "Козак з казок",
    "Racecar"
]

for s in test_strings:
    result = "є паліндромом" if is_palindrome(s) else "не є паліндромом"
    print(f"'{s}' {result}")