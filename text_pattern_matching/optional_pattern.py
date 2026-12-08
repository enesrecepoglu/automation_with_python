import re 
# ? means that the previous char or decimal is optional
pattern = re.compile(r'42!?')
found_pattern = pattern.search('42!')
print(found_pattern)
found_pattern = pattern.search('42')
print(found_pattern)
# notice that '42?!' and '42!?' are different
pattern = re.compile(r'42?!')
found_pattern = pattern.search('4!')
print(found_pattern)
