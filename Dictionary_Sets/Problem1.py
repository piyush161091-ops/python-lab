words = {
    "madad":"help",
    "salam":"hello",
    "ketab":"book",
    "doost":"friend",
    "khaneh":"house",
    "madad":"help2", # duplicate key example
    "sobhaneh":"help", # duplicate value example
}

word = input("Enter the word you want meaning of: ")

print(words[word])