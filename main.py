import random

states_and_capitals = {'Alabama': 'Montgomery', 'Alaska': 'Juneau', 'Arizona':
'Phoenix', 'Arkansas': 'Little Rock', 'California': 'Sacramento', 'Colorado':
'Denver', 'Connecticut': 'Hartford', 'Delaware': 'Dover', 'Florida':
'Tallahassee', 'Georgia': 'Atlanta', 'Hawaii': 'Honolulu', 'Idaho': 'Boise',
'Illinois': 'Springfield', 'Indiana': 'Indianapolis', 'Iowa': 'Des Moines',
'Kansas': 'Topeka', 'Kentucky': 'Frankfort', 'Louisiana': 'Baton Rouge',
'Maine': 'Augusta', 'Maryland': 'Annapolis', 'Massachusetts': 'Boston',
'Michigan': 'Lansing', 'Minnesota': 'Saint Paul', 'Mississippi': 'Jackson',
'Missouri': 'Jefferson City', 'Montana': 'Helena', 'Nebraska': 'Lincoln',
'Nevada': 'Carson City', 'New Hampshire': 'Concord', 'New Jersey': 'Trenton',
'New Mexico': 'Santa Fe', 'New York': 'Albany', 'North Carolina': 'Raleigh',
'North Dakota': 'Bismarck', 'Ohio': 'Columbus', 'Oklahoma': 'Oklahoma City',
'Oregon': 'Salem', 'Pennsylvania': 'Harrisburg', 'Rhode Island': 'Providence',
'South Carolina': 'Columbia', 'South Dakota': 'Pierre', 'Tennessee':
'Nashville', 'Texas': 'Austin', 'Utah': 'Salt Lake City', 'Vermont':
'Montpelier', 'Virginia': 'Richmond', 'Washington': 'Olympia', 'West Virginia':'Charleston', 'Wisconsin': 'Madison', 'Wyoming': 'Cheyenne'}

states = list(states_and_capitals.keys())
capitals = list(states_and_capitals.values())

number_of_tests = 3
    
for i in range(number_of_tests):
    question_file = open(f'qs/question_{i + 1}.txt', 'w')
    
    question_file.write(f'Name:\nDate:\nGroup: {i + 1}\n\n')
    
    question_file.close()
    
    answer_file = open(f'as/answer_{i + 1}.txt', 'w')
    
    answer_file.write(f'\n\nGroup: {i + 1}\n\n')
    
    answer_file.close()
    
    shuffled_states = states.copy()
    
    random.shuffle(shuffled_states)
    
    for j in range(50):
        
        question_file = open(f'qs/question_{i + 1}.txt', 'a')
    
        question_file.write(f'\n{j + 1}. Capital of {shuffled_states[j]} is:\n')
        
        question_file.close()
        
        answer_file = open(f'as/answer_{i + 1}.txt', 'a')
    
        answer_file.write(f'\n{j + 1}. Capital of {shuffled_states[j]} is:\n')
        
        answer_file.close()
        
        letters = ['A', 'B', 'C', 'D']
        
        random_number = random.randint(0, 3)
        
        for k in range(4):
            
            correct_answer_capital = states_and_capitals[shuffled_states[j]]
            
            random_answers_list = random.sample(range(49), 4)
            
            copied_capitals = capitals.copy()
            copied_capitals.remove(correct_answer_capital)
            random.shuffle(copied_capitals)
            
            answer_file = open(f'as/answer_{i + 1}.txt', 'a')
            
            if k == random_number:
                random_answers_list[random_number] = correct_answer_capital
                answer_file.write(f'\t{letters[k]}. {random_answers_list[k]} (Correct)\n')
                
                
            else:
                random_answers_list[k] = copied_capitals[random_answers_list[k]]
                answer_file.write(f'\t{letters[k]}. {random_answers_list[k]}\n')
                
            answer_file.close()
            
            question_file = open(f'qs/question_{i + 1}.txt', 'a')
    
            question_file.write(f'\t{letters[k]}. {random_answers_list[k]}\n')
        
            question_file.close()
            
            