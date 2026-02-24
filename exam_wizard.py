print('''WELCOME TO THE GOVERNMENT EXAM WIZARD
Answer the questions carefully
Best of Luck....
''')

questions = [
    {
        'question': 'What is government?',
        'keywords': {'authority': 3, 'state': 2, 'people': 1, 'control': 2}
    },
    {
        'question': 'Define Domacracy.',
        'keywords': {'people': 2, 'vote': 3, 'election': 2, 'rule': 1}
    },
    {
        'question': 'What is separation of power?',
        'keywords': {'legislative': 3, 'executive': 3, 'judiciary': 3, 'division': 2}
    },
    {
        'question': 'What is a constitution?',
        'keywords': {'law': 3, 'supreme': 3, 'rules': 2, 'state': 2}
    },
    {
        'question': 'What is rule of law?',
        'keywords': {'equality': 3, 'law': 2, 'rights': 3, 'justice': 2}
    }
]

total_score = 0
max_score = 0

for q in questions:
    print(q['question'])
    answer = input('Enter your answer: ').lower()

    score = 0
    for word, weight in q['keywords'].items():
        max_score += weight
        if word in answer:
            score += weight
    print(f'You scored {score} for this question. \n')

    total_score += score

print(f'Your total score: {total_score} / {max_score}')