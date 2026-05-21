from stack import Stack
from circular_queue import CircularQueue


def is_palindrome(test_word):
	pal = Stack()
	stupid = []
	dumb = []
	for char in test_word:
		pal.push(char)
		stupid.append(char)
	for char in test_word:
		dumb.append(pal.pop())
		print(stupid)
		print(dumb)
	return dumb == stupid

def check_brackets():
	pass # overwrite with your code here
	
	
######
# test is_palindrome
######

print(is_palindrome("radar"))  # Correct output: True
print(is_palindrome("tower"))  # Correct output: False

######
# test check_brackets
######

print(check_brackets("{[()]}"))  # Correct output: True
print(check_brackets("{[(])}"))  # Correct output: False
print(check_brackets("{{[[(())]]}}"))  # Correct output: True