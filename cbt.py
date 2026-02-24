print('''Welcome to MY CBT.
Answer each question by picking from A - D
''')

result = 0

while True:
    print('''1. What is 2 + 2?
a) 3
b) 4
c) 5
d) 6''')
    first_question = input('Enter an option from a - d: ').lower().strip() == 'b'
    if first_question:
        result += 1
    else:
        result += 0

    print('''2. What color is the sky on a clear day?
a) green
b) beige
c) sky blue
d) Blue''')
    second_question = input('Enter an option from a - d: ').lower().strip() == 'd'
    if second_question:
        result += 1
    else:
        result += 0
    
    print('''3. How many legs does a spider have?
a) 8
b) 10
c) 7
d) 9''')
    third_question = input('Enter an option from a - d: ').lower().strip() == 'a'
    if third_question:
        result += 1
    else:
        result += 0
    
    print('''4. What sound does a cow make?
a) Hiss
b) Bark
c) Moo
d) Snort''')
    fourth_question = input('Enter an option from a - d: ').lower().strip() == 'c'
    if fourth_question:
        result += 1
    else:
        result += 0

    print('''5. What is the opposite of 'hot'?
a) Warm
b) Boiling
c) Cool
d) Cold''')
    fifth_question = input('Enter an option from a - d: ').lower().strip() == 'd'
    if fifth_question:
        result += 1
    else:
        result += 0
    break


print (f'You scored {result} Points')
print('Thanks for Participating 🙏....')
