import turtle
turtle.bgcolor("#FFCCF9")
t = turtle.Turtle()
t.hideturtle()
t.speed(10)
t.pensize(4)
t.color("#FF69AF") 
t.fillcolor("#FF69AF")
t.begin_fill() 

#t.left(360)
#t.forward(180)
#t.left(360) 
#t.forward(150) 
#t.pendown()

t.left(140)              # first big heart                                                                                                      <heart
t.forward(180) #                          ^first side
t.circle(-90, 200) 

t.left(120) #                             ^second side
t.circle(-90, 200)
t.forward(180)
t.end_fill() 

t.penup() #                                                                                                                                      <second heart
t.setheading(0)
t.goto(0, 30)
t.color("#FF1C86")
t.fillcolor("#FF1C86")
t.begin_fill()
t.pendown()
t.left(140)              # <second smaller darker heart 
t.forward(140) #                          ^first side
t.circle(-70, 200) 


t.left(120) #                             ^second side
t.circle(-70, 200)
t.forward(140)
t.end_fill() 

t.penup() #                                                                                                                                     <third heart
t.setheading(0)
t.goto(0, 50)
t.color("#CE0060")
t.fillcolor("#CE0060")
t.begin_fill()
t.pendown()
t.left(140)              # <third smallest darkest heart
t.forward(103) #                           ^first side
t.circle(-50, 200) 


t.left(120) #                              ^second side
t.circle(-50, 200)
t.forward(103)
t.end_fill() 



turtle.done()
