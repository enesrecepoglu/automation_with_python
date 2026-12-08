import re

name_pattern = re.compile(r'First Name: (.*) Last Name: (.*)')
name_match = name_pattern.search('First Name: Al Last Name: Sweigart')
print("First name: "+name_match.group(1))
print("Last name: "+name_match.group(2))
