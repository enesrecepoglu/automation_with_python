import re

pattern = re.compile(r'\d+\s\w+')
matched_words = pattern.findall('12 drummers, 11 pipers, 10 lords, 9 ladies, 8 maids, \
            7 swans, 5 geese, 5 rings, 4 birds, 3 hens, 2 doves, 1 partridge')
print(matched_words)
num_pattern = re.compile(r'\d+')
num_list = num_pattern.findall('12 drummers, 11 pipers, 10 lords, 9 ladies, 8 maids, \
            7 swans, 5 geese, 5 rings, 4 birds, 3 hens, 2 doves, 1 partridge')
print(num_list)
word_pattern = re.compile(r'\b[a-zA-Z]+\b')
word_list = word_pattern.findall('12 drummers, 11 pipers, 10 lords, 9 ladies, 8 maids,\
    7 swans, 5 geese, 5 rings, 4 birds, 3 hens, 2 doves, 1 partridge')
print(word_list)
print(len(word_list))