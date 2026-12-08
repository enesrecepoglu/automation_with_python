import re

# * means zero occurence or more
pattern = re.compile('Eggs( and spam)*')
print(pattern.search('Eggs'))
print(pattern.search('Eggs and spam'))
print(pattern.search('Eggs and spam and spam'))
# + means one occurence or more
pattern = re.compile('Eggs( and spam)+')
print(pattern.search('Eggs'))
print(pattern.search('Eggs and spam'))