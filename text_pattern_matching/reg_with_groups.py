import re

phone_re = re.compile(r'(\d{3})-(\d{3}-\d{4})')
# it can be re.compile(r'(\d\d\d)-(\d\d\d\d-\d\d\d\d)')
mo = phone_re.search("My phone number is 415-555-4242.")
print(mo.group(0))
print(mo.group(1))
print(mo.group(2))
print(mo.groups())
area_code, main_num = mo.groups()
print(area_code)
print(main_num)