words = ['cat','banana','dog','apple']
longwords = []

for word in words:
    if len(word) >= 5:
        longwords.append(word)
        
print(f"Long words: {longwords}")