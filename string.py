# 1. Palindrome Check
s = input("Enter a string: ")

if s.lower() == s.lower()[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")


# 2. Count Vowels, Consonants and Characters
vowels = 0
consonants = 0
characters = 0

for ch in s:
    if ch.isalpha():
        characters += 1

        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Total Characters:", characters)


# 3. Reverse Words in a Sentence
sentence = input("Enter a sentence: ")

words = sentence.split()
reverse = " ".join(words[::-1])

print("Reversed Words:", reverse)


# 4. Capitalise Each Word
result = sentence.title()

print("Capitalised Sentence:", result)


# 5. Capitalise Using split() and join()
result = " ".join(word.capitalize() for word in sentence.split())

print("Using split() and join():", result)