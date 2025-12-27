# https://youtube.com/@PyTerminator

from collections import Counter

def is_anagram(*args):
    repo = [Counter(word.lower()) for word in args]
    result = all(c == repo[0] for c in repo)
    return result


word_1, word_2 = "Listen", "Silent"

print(
    is_anagram(word_1, word_2)    
)

# https://edube.org/sandbox/eba66c24-e31b-11f0-a043-1f183bcad483
