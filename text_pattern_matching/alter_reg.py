import re

pattern = re.compile(r'Cat(erpillar|astrophe|ch|egory)')
match = pattern.search('Catch me if you can.')
print(match.group())
print(match.group(1))

find_all_pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
print(find_all_pattern.findall('Cell: 415-555-9999 Work: 212-555-0000'))