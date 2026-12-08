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

pattern = re.compile(r'(\d{3}-)?\d{3}-\d{4}')
match_1 = pattern.search("My number is 415-555-4242")
print(match_1.group())

match_2 = pattern.search("My number is 555-4242")
print(match_2.group())
