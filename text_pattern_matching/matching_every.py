import re

name_pattern = re.compile(r'First Name: (.*) Last Name: (.*)')
name_match = name_pattern.search('First Name: Al Last Name: Sweigart')
print("First name: "+name_match.group(1))
print("Last name: "+name_match.group(2))

lazy_pattern = re.compile(r'<.*?>')
match1 = lazy_pattern.search('<To serve man> for dinner.>')
print(match1.group())

greedy_pattern = re.compile(r'<.*>')
match2 = greedy_pattern.search('<To serve man> for dinner.>')
print(match2.group())