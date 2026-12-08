import re

at_re = re.compile(r'.at')
at = at_re.findall('The cat in the hat sat on the flat mat')
print(at)

email_pattern = re.compile(r'[a-zA-Z]+\@[a-zA-Z]+\.[a-zA-Z]+')
email = email_pattern.findall('live@gmail.com')
print(email)