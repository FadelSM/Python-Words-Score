import sys

def is_vowel(letter):
    # Di soal ini, 'y' dianggap vokal
    return letter in ['a', 'e', 'i', 'o', 'u', 'y']

def score_words(words):
    score = 0
    for word in words:
        num_vowels = 0
        for letter in word:
            if is_vowel(letter):
                num_vowels += 1
        
        # Aturan: Genap = 2 poin, Ganjil = 1 poin
        if num_vowels % 2 == 0:
            score += 2
        else:
            score += 1
    return score

# --- Bagian Input (Pastikan ini ada agar tidak "no response") ---
n = int(input())
words = input().split()
print(score_words(words))
