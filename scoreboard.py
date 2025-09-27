from turtle import Turtle

ALIGNMENT = "center"
FONT = ('Courier', 12, 'bold')
BIG_FONT = ('Courier', 18, 'bold')
class Scoreboard(Turtle):


    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.color("white")
        self.goto(0,270)
        self.hideturtle()
        self.score_update()


    def score_update(self):
        self.write(f"Score = {self.score}", False, align=ALIGNMENT, font=FONT)



    def game_over(self):
        self.goto(0,0)

        self.write("GAME OVER!", False, align=ALIGNMENT, font= BIG_FONT)



    def increase_score(self):
        self.score += 1
        self.clear()
        self.score_update()
        print(self.score)

