import turtle
import time
import winsound

wind=turtle.Screen()

wind.title("Ping Pong Game")
wind.bgcolor("black")
wind.setup(width=800,height=600)
wind.tracer(0)

madrab1=turtle.Turtle()
madrab1.speed(0)
madrab1.shape("square")
madrab1.color("blue")
madrab1.penup()
madrab1.goto(-350,0)
madrab1.shapesize(stretch_wid=5,stretch_len=1)


madrab2=turtle.Turtle()
madrab2.speed(0)
madrab2.shape("square")
madrab2.color("red")
madrab2.penup()
madrab2.goto(350,0)
madrab2.shapesize(stretch_wid=5,stretch_len=1)


ball=turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.penup()
ball.goto(0,0)
ball.dx=1.4
ball.dy=1.4

score=turtle.Turtle()
score1=0
score2=0
score.speed(0)
score.penup()
score.color("white")
score.hideturtle()
score.goto(0,260)
score.write("Player1:{} Player2:{}".format(score1,score2),align="center",font=("courier",20,"normal"))

def madrab1_up():
    y=madrab1.ycor()
    y+=20
    madrab1.sety(y)

def madrab1_down():
    y=madrab1.ycor()
    y-=20
    madrab1.sety(y)

def madrab2_up():
    y=madrab2.ycor()
    y+=20
    madrab2.sety(y)

def madrab2_down():
    y=madrab2.ycor()
    y-=20
    madrab2.sety(y)
                

#keyboard

wind.listen()
wind.onkeypress(madrab1_up,"w")
wind.onkeypress(madrab1_down,"s")
wind.onkeypress(madrab2_up,"Up")
wind.onkeypress(madrab2_down,"Down")

while True:
        wind.update()
        ball.setx(ball.xcor() + ball.dx)
        ball.sety(ball.ycor() + ball.dy)
        if ball.ycor()>290:
            ball.sety(290)
            ball.dy*=-1
        if ball.ycor()<-290:
            ball.sety(-290)
            ball.dy*=-1
        if ball.xcor()>390:
            ball.goto(0,0)
            ball.dx*=-1
            score1+=1
            score.clear()
            score.write("Player1:{} Player2:{}".format(score1,score2),align="center",font=("courier",20,"normal"))

        if ball.xcor()<-390:
            ball.goto(0,0)
            ball.dx*=-1
            score2+=1
            score.clear()
            score.write("Player1:{} Player2:{}".format(score1,score2),align="center",font=("courier",20,"normal"))
        time.sleep(0.003)
        if((ball.xcor()>340 and ball.xcor()<350) and (ball.ycor()<madrab2.ycor()+40 and ball.ycor()>madrab2.ycor()-40)):
            ball.setx(340)
            ball.dx*=-1
        if((ball.xcor()<-340 and ball.xcor()>-350) and (ball.ycor()<madrab1.ycor()+40 and ball.ycor()>madrab1.ycor()-40)):
            ball.setx(-340)
            ball.dx*=-1
        if score1 == 10:
           score.goto(0, 0)
           madrab1.hideturtle()
           madrab2.hideturtle()
           ball.hideturtle()
           score.clear()
           score.write("🏆 Player 1 Wins!", align="center", font=("Courier", 24, "bold"))
           wind.update()  
           winsound.Beep(1000, 300)
           winsound.Beep(1200, 300)
           time.sleep(3)
           break
        if score2 == 10:
           score.goto(0, 0)
           madrab1.hideturtle()
           madrab2.hideturtle()
           ball.hideturtle()
           score.clear()
           score.write("🏆 Player 2 Wins!", align="center", font=("Courier", 24, "bold"))
           wind.update() 
           winsound.Beep(1000, 300)
           winsound.Beep(1200, 300)
           time.sleep(3)
           #wind.bye()
           break



            
