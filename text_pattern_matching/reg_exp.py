import re

phone_number_patter_obj = re.compile(r'\d{3}-\d{3}-\d{4}')
match_obj = phone_number_patter_obj.search('My number is 415-555-4242.')
print(match_obj.group())