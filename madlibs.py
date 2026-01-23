with open("story.txt", "r", encoding="utf-8") as f:
    story = f.read()

words = set()
start_of_word = -1
target_start = "<"
target_end = ">"

for i, char in enumerate(story):
    if char == target_start:
        start_of_word = i

    if char == target_end and start_of_word != -1:
        found_word = story[start_of_word:i+1]
        words.add(found_word)
        start_of_word = -1

answers = {}
for word in words:
    answer = input("Enter a word for" + word +": ")
    answers[word] = answer

print(answer)


for word in words: 
    story = story.replace(word, answers[word])

print(story)