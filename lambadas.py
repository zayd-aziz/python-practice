'''
def double(x):
    return x * 2

double = lambda x: x*2
'''
words = ["banana", "kiwi", "apple", "fig", "cherry"]
print(sorted(words, key=lambda word: len(word)))
print(max(words, key=lambda x: len(x)))
print(sorted(words, key=lambda y: y[-1]))


