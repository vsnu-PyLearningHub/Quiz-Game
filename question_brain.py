class QuestionBrain:
    def __init__(self, que_list):
        self.score = 0
        self.num_que = 0
        self.que_list = que_list
        self.game_over = False

    def next_question(self):
        current_question = self.que_list[self.num_que]
        user_question = input(f'Q{self.num_que+1}. {current_question.text} (True/False): ')
        if user_question == "off":
            self.game_over = True
            return
        self.num_que += 1
        self.check_answer(user_question, current_question.answer)

    def check_answer(self, user, correct):
        if user.lower() == correct.lower():
            self.score+=1
            print(f'You got the right answer, your score is: {self.score}')
        else:
            print(f'You are wrong! your score is: {self.score}')
        # print(f'You score is: {self.score}/{self.num_que}')

