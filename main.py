from data import question_data
from question import Question
from question_brain import QuestionBrain
from art import logo

print(logo)

question_bank = []
for i in question_data:
    question_text = i['question']
    question_answer = i['correct_answer']
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)

question = QuestionBrain(question_bank)
while not question.game_over and question.num_que < len(question_bank):
        question.next_question()
print('This Quiz ended')
print(f'The final score is: {question.score}/{question.num_que}')