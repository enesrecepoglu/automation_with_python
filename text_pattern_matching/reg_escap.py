import re

pattern = re.compile(r'(\(\d\d\d\)) (\d\d\d-\d\d\d\d)')
phone_number = pattern.search('My phone number is (415) 555-4242')
print(phone_number.group(1))
print(phone_number.group(2))