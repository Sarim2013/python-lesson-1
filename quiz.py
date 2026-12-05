import pgzrun, random
from pygame import Rect
TITLE = "Quiz Master"
WIDTH = 800
HEIGHT = 550
marque_box = Rect(0,0, 800,60) #(x,y, w,h)
question_box = Rect(20,80, 550,150)
timer_box = Rect(630,80, 150,150)
skip_box = Rect(630,240, 150,300)
ans_box_1 = Rect(20,250, 245,120)
ans_box_2 = Rect(320,250, 245,120)
ans_box_3 = Rect(20,400, 245,120)
ans_box_4 = Rect(320,400, 245,120)

answer_boxes = [ans_box_1, ans_box_2, ans_box_3, ans_box_4]
#game variables
score = 0
time_left = 10
marque_message = ""
is_game_over = False

question_file_name="quizmaster\\questions.txt"
questions=[]
question_count=0 #total number of questions
question_index=0 #current question number


def draw():
    screen.fill("black")
    screen.draw.filled_rect(marque_box, "black")
    screen.draw.filled_rect(question_box, "red")
    screen.draw.filled_rect(timer_box, "red")
    screen.draw.filled_rect(skip_box, "green")
    #to draw answer boxes
    for ans_box in answer_boxes:
        screen.draw.filled_rect(ans_box, "orange")

    #marque box message
    marque_message = "Welcome To Quiz Master"
    marque_message += f"Q: {question_index} out of {question_count}"
    # to display marque text
    screen.draw.textbox(marque_message, marque_box, 
                     color = "white")
    #textbox for timer
    screen.draw.textbox(str(time_left), timer_box, color = "white",
                     shadow = (0.5, 0.5),
                     scolor = "dim gray")
    #skipbox text
    screen.draw.textbox("SKIP", skip_box, color = "white", shadow = (0.5, 0.5),
                     scolor = "dim gray",angle = -90)

    #display question_box text
    screen.draw.textbox(question[0].strip(),question_box, color = "white",
                        shadow = (0.5, 0.5), scolor = "dim gray")
    #answerbox text
    index = 1
    for ans_box in answer_boxes:
        screen.draw.textbox(question[index].strip(), ans_box, color = "white")
        index += 1

def update():
    move_marque()

def move_marque():
    marque_box.x -= 2
    if marque_box.right < 0:
        marque_box.left = WIDTH


def read_question_file():
    global question_count, questions
    q_file = open(question_file_name, "r")
    for question in q_file:
        questions.append(question)
        question_count += 1
    q_file.close()

def read_next_ques():
    global question_index
    question_index += 1
    return questions.pop(0).split("|")

def on_mouse_down(pos):
    index = 1
    for box in answer_boxes:
        if box.collidepoint(pos):
            if index == int(question[5]):
                correct_answer()
            else:
                game_over()
        index += 1
    if skip_box.collidepoint(pos):
        skip_question()

def correct_answer():
    global score, question, time_left, questions
    score += 1
    if questions:  #if there are more questions left in the questions list
        question = read_next_ques()
        time_left = 10
    else:
        game_over()

def game_over():
    global question, time_left, is_game_over
    message = f"Game Over!, You got {score} questions correct!"
    question = [message, "-","-","-","-",5]
    time_left = 0
    is_game_over = True

def skip_question():
    global question, time_left
    if questions and not is_game_over:
        question = read_next_ques()
        time_left = 10
    else:
        game_over()

def update_time_left():
    global time_left
    if time_left:
        time_left -= 1
    else:
        game_over()

read_question_file()

question = read_next_ques()

clock.schedule_interval (update_time_left, 1)



pgzrun.go()
