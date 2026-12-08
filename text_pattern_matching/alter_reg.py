import re

pattern = re.compile(r'Cat(erpillar|astrophe|ch|egory)')
match = pattern.search('Catch me if you can.')
print(match.group())
print(match.group(1))

find_all_pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
matched_phone_nums = \
    find_all_pattern.\
        findall('Cell: 415-555-9999 Work: 212-555-0000')#no groups
print(matched_phone_nums)
print(type(matched_phone_nums))

find_all_pattern_with_g = re.compile(r'(\d{3})-(\d{3})-(\d{4})')
matched_phone_nums_g = \
    find_all_pattern_with_g.\
        findall('Cell: 415-555-9999 Work: 212-555-0000')#no groups
print(matched_phone_nums_g)
print(type(matched_phone_nums_g))

