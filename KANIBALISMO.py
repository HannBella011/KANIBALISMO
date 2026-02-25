import time
import turtle
import random

def setup_turtle():
    """Setup turtle graphics window"""
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.setup(width=800, height=600)
    screen.title("KANIBALISMO")
    screen.tracer(0)
    
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()
    
    return screen, pen

def flash_colors(screen, duration=3):
    """Flash background colors between black and red"""
    colors = ["black", "red"]
    start_time = time.time()
    
    while time.time() - start_time < duration:
        for color in colors:
            screen.bgcolor(color)
            screen.update()
            time.sleep(0.1)
    
    screen.bgcolor("black")
    screen.update()

def type_text_turtle(screen, text, y_position, delay=0.08, color="white", is_large=False):
    """Type out text character by character using turtle"""
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()
    
    if is_large:
        font_size = 24
        font = ("Consolas", font_size, "bold")
    else:
        font_size = 18
        font = ("Consolas", font_size, "normal")
    
    pen.goto(-350, y_position)
    pen.color(color)
    
    for i, char in enumerate(text):
        pen.write(char, font=font, move=True)
        screen.update()
        time.sleep(delay)
    
    return pen
def main():
    try:
        screen, pen = setup_turtle()
        
        flash_colors(screen, 1)
        
        lyrics = [
            ("KANIBALISMO", 1.5),
            ("'di ka matiis", 1.5),
            ("kapag inalis mo", 1.2),
            ("ika'y mami-miss", 1.3),
            ("'di nagmamalinis", 4.5),
            ("Oh, ika'y mami-miss", 4.2),
            ("'di ka matitiis", 4.5),
            ("tatlo na sais", 4.2), 
            ("pag-ibig mong kay tamis...", 4.0)
        ]
        
        previous_turtles = []
        
        y_position = 200
        
        for i, (line, delay) in enumerate(lyrics):
            for prev_turtle in previous_turtles:
                prev_turtle.color("gray")
            
            is_large = (i == 0)
            
            current_turtle = type_text_turtle(screen, line, y_position, 0.08, "red", is_large)
            previous_turtles.append(current_turtle)
            
            time.sleep(delay)
            y_position -= 40
        
        pen.goto(0, -200)
        pen.color("yellow")
        pen.write("Lyrics complete! Click to exit...", align="center", font=("Arial", 16, "normal"))
        screen.update()
        
        screen.exitonclick()
        
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
