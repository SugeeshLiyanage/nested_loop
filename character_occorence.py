word = input("enter the word")
char = input("enter the character")
i = 0
count = 0
while (i < len(word)):
    if (word[i] == char):
        count = count + 1
    i = i + 1
print("the number of times",char,"apeared",count,"times")