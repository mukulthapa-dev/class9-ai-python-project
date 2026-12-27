# Program 12: to count vowels in a string
# Aim: to count the vowels present in a string

text = "python"
count = 0
for ch in text:
    if ch in "aeiouAEIOU":
        count = count + 1
print("Number of vowels =", count)

# Result: Thus, the number of vowels in the given string was counted successfully.