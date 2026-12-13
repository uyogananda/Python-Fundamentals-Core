import re
from collections import Counter

paragraph =input("Enter a Paragraph :")

words = re.findall(r"\b[A-Za-z]+\b",paragraph.lower())


frequency = Counter(words)

unique_words=set(words)

count_words=len(words)

count_unique_words=len(unique_words)

if words:
    max_count=max(frequency.values())
    min_count=min(frequency.values())

    most_common_words=[word for word , count in frequency.items()
                       if count==max_count ]
    least_common_words=[word for word,count in frequency.items()
                        if count==min_count]

    more_than_once=[word for word,count in frequency.items()
                    if count>1 ]

longest_length=max(map(len,words))

longest_words = { word for word in unique_words
                if len(word)==longest_length}



print("Total Words :",count_words)
print("Total Unique Words :",len(unique_words))
print("Most common Words :",most_common_words)
print("least common Words :",least_common_words)
print("Word Appear More than once  :",more_than_once)
print("longest Words :",longest_words)


