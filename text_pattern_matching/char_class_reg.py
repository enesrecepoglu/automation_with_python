import re

vowel_pattern = re.compile(r'[aeiouAEIOU]')
found_vowels = vowel_pattern.findall('RoboCop eats BABAT FOOD.')
print(f"All vowels: ["+', '.join(found_vowels)+"]")
consonant_patter = re.compile(r'[^aeiouAEIOU]')
found_Non_vowels = consonant_patter.findall('RoboCop eats BABAT FOOD.')
print(f"All Non vowels: ["+', '.join(found_Non_vowels)+"]")

