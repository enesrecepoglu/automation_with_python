import re

# * means zero occurence or more
pattern = re.compile('Eggs( and spam)*')
print(pattern.search('Eggs'))
print(pattern.search('Eggs and spam'))
print(pattern.search('Eggs and spam and spam'))
# + means at least one occurence or more
pattern = re.compile('Eggs( and spam)+')
print(pattern.search('Eggs'))
print(pattern.search('Eggs and spam'))

haRegex = re.compile(r'(Ha){3}')
match1 = haRegex.search('HaHaHa')
print(match1.group())
match2 = haRegex.search('HaHa')
print(match2 == None)
# means matching at least 3 instances of Ha
haRegex = re.compile(r'(Ha){3,}')
match1 = haRegex.search('HaHaHaHa')
print(match1.group())

greedy_pattern = re.compile(r'(Ha){3,5}')
match1 = greedy_pattern.search('HaHaHaHaHa')
print(match1.group())

# lazy expression will match the minimum time of occurence which is 3
lazy_pattern = re.compile(r'(Ha){3,5}?')
match2 = lazy_pattern.search('HaHaHaHaHa')
print(match2.group())