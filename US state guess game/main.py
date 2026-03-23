import pandas
from turtle import Turtle, Screen

turtle = Turtle()
screen = Screen()
screen.title("State Guessing Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
US_state_data = pandas.read_csv("50_states.csv")
# print(US_state_data["state"])
game_is_on = True
score = 0
correct_states = []
while game_is_on:
    user_input = screen.textinput(title=f"Guess the State {score}/50", prompt="Type state name?").title()
    state_info = US_state_data[US_state_data["state"] == str(user_input)]

    if user_input == "Exit":
        game_is_on = False
        not_guessed = [state for state in US_state_data["state"] if state not in correct_states]
        df = pandas.DataFrame(not_guessed)
        df.to_csv("states_remaining.csv")
        break

    for i in US_state_data["state"]:
        if i == user_input:
            correct_states.append(user_input)
            t = Turtle()
            score += 1
            new_x = state_info["x"].iloc[0]
            new_y = state_info["y"].iloc[0]
            t.hideturtle()
            t.penup()
            t.goto(new_x, new_y)
            t.write(f"{user_input}",move=False)

    if score == 50:
        game_is_on = False

screen.mainloop()
# screen.exitonclick()