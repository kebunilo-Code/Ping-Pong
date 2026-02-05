import turtle as tl
import time
class PONG:
    def __init__(self):
        self.create_window()
        self.leftpaddle()
        self.rightpaddle()
        self.create_ball()
        self.create_score()
        self.keys()
        self.game()
    def create_window(self):
        self.root = tl.Screen()
        self.root.title("PONG GAME")
        self.root.bgcolor("white")
        self.root.setup(width=600, height=400)
        self.root.setup(width=600, height=400)
        self.root.tracer(0)
    def leftpaddle(self):
        self.left_paddle = tl.Turtle()
        self.left_paddle.speed(0)
        self.left_paddle.shape('square')
        self.left_paddle.color("black")
        self.left_paddle.shapesize(stretch_wid=7, stretch_len=1.2)
        self.left_paddle.penup()
        self.left_paddle.goto(-280,0)

    def rightpaddle(self):
        self.right_paddle = tl.Turtle()
        self.right_paddle.speed(0)
        self.right_paddle.shape('square')
        self.right_paddle.color("black")
        self.right_paddle.shapesize(stretch_wid=7, stretch_len=1.2)
        self.right_paddle.penup()
        self.right_paddle.goto(280,0)

    def create_ball(self):
        self.ball = tl.Turtle()
        self.ball.speed(0)
        self.ball.shape('circle')
        self.ball.color('black')
        self.ball.penup()
        self.ball.goto(0,0)
        self.ball_direction_x = 0.2
        self.ball_direction_y = 0.2

    def create_score(self):
        self.score = tl.Turtle()
        self.score.speed(0)
        self.score.color('blue')
        self.score.penup()
        #self.score.hideturtle()
        self.score.goto(0,100)
        self.score.write("Left: 0    Right: 0", align = "center", font = ("Courier", 24, "normal"))

    def left_paddle_up(self):
        y = self.left_paddle.ycor()
        if y < 200:
            y = y + 20
            self.left_paddle.sety(y)

    def left_paddle_down(self):
        y = self.left_paddle.ycor()
        if y > -200:
            y = y - 20
            self.left_paddle.sety(y)

    def right_paddle_up(self):
        y = self.right_paddle.ycor()
        if y < 200:
            y = y + 20
            self.right_paddle.sety(y)

    def right_paddle_down(self):
        y = self.right_paddle.ycor()
        if y > -200:
            y = y - 20
            self.right_paddle.sety(y)

    def keys(self):
        self.root.listen()
        self.root.onkeypress(self.left_paddle_up, "w")
        self.root.onkeypress(self.left_paddle_down, "s")
        self.root.onkeypress(self.right_paddle_up, "Up")
        self.root.onkeypress(self.right_paddle_down, "Down")

    def game(self):
        left_player = 0
        right_player = 0
        while True:
            self.root.update()

            self.ball.setx(self.ball.xcor() + self.ball_direction_x)
            self.ball.sety(self.ball.ycor() + self.ball_direction_y)
            if self.ball.ycor() > 190:
                self.ball.sety(190)
                self.ball_direction_y *= -1

            if self.ball.ycor() < -190:
                self.ball.sety(-190)
                self.ball_direction_y *= -1

            if self.ball.xcor() > 300:
                #self.ball.goto(0,0)
                self.ball_direction_x *= -1
                left_player += 1
                self.score.clear()
                self.score.write("Left_player : {}    Right_player: {}".format(left_player, right_player), align="center", font=("Courier", 24, "normal"))

            if self.ball.xcor() < -300:
                #self.ball.goto(0,0)
                self.ball_direction_x *= -1
                right_player += 1
                self.score.clear()
                self.score.write("Left_player : {}    Right_player: {}".format(left_player, right_player), align="center", font=("Courier", 24, "normal"))

            if (self.ball.xcor() > 210 and self.ball.xcor() < 220) and (self.ball.ycor() < self.right_paddle.ycor() + 40 and self.ball.ycor() > self.right_paddle.ycor() - 40):
                self.ball.setx(210)
                self.ball_direction_x *= -1


            if (self.ball.xcor() < -210 and self.ball.xcor() > -220) and (self.ball.ycor() < self.left_paddle.ycor() + 40 and self.ball.ycor() > self.left_paddle.ycor() - 40):
                self.ball.setx(-210)
                self.ball_direction_x *= -1

def main():
    PONG()
if __name__ == '__main__':
    main()