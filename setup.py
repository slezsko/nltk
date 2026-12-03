import nltk
nltk.download('names')
from nltk.corpus import names
from nltk import FreqDist
male_names = names.words('male.txt')
male_last_letters = []
for name in male_names:
    letter = name[-1].lower()
    male_last_letters.append(letter)
female_names = names.words('female.txt')
female_last_letters = []
for name in female_names:
    letter = name[-1].lower()
    female_last_letters.append(letter)
male_freq = FreqDist(male_last_letters)
female_freq = FreqDist(female_last_letters)
male_top5 = male_freq.most_common(5)
female_top5 = female_freq.most_common(5)
print("Мужские имена, топ-5 последних букв:", male_top5)
print("Женские имена, топ-5 последних букв:", female_top5)