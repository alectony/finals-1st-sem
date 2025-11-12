import tkinter as tk
from tkinter import ttk, messagebox, PhotoImage
import random

# Lesson Dictionaries/list
lessons = [
    {
        "id": 1,
        "title": "Introduction",
        "content": """Programming is the process of writing a set of instructions that a computer can understand and execute to perform specific tasks.

It allows humans to communicate with machines using logical and structured commands. Through programming, we can build applications, automate processes, analyze data, and solve real-world problems.

Programming is everywhere—inside websites, mobile apps, games, robots, and even the systems that power cars and appliances. It is the foundation of modern technology.

Python is one of the most beginner-friendly programming languages. Its simple and readable syntax allows beginners to focus more on logic rather than memorizing complex rules.

For example:
print("Hello, world!")

This line tells Python to display the text Hello, world! on the screen. From that single line, you are already communicating with your computer.

In this lesson, you will learn:
- What programming is and why it matters.
- How computers follow instructions step by step.
- Why Python is an ideal language for beginners.

Think of programming as giving step-by-step directions to a computer. The clearer your directions, the better your results."""
    },

    {
        "id": 2,
        "title": "What is Programming",
        "content": """Programming is the act of designing and writing a sequence of instructions that tell a computer how to accomplish a goal.

Each instruction is called a statement. Python reads and executes these statements from top to bottom.

Example:
print("I love Python!")
print("It is easy to learn.")

Python executes these lines one after another, just like following steps in a recipe.

Common types of instructions include:
- Displaying information with print()
- Performing mathematical operations
- Making decisions using conditions
- Storing information in variables

Programming teaches logical thinking and problem-solving. Every program you write starts by identifying a goal, breaking it down into smaller steps, and writing code that performs each one.

In this lesson, you will learn how Python interprets and executes instructions, and why clear, structured thinking is essential for writing good code."""
    },
    {
        "id": 3,
        "title": "Python Print Syntax",
        "content": """The print() function is used to display output in Python.
It can show text, numbers, or the value of variables on the screen.

The syntax is simple:
print("Hello, World!")

The text inside quotation marks is displayed exactly as written.
You can also print numbers or the result of calculations:
print(2 + 3)  # Output: 5

The print() function is useful for:
- Showing messages to users
- Debugging code
- Displaying results of calculations

Understanding print() is essential because it allows you to communicate with users and check if your program is working correctly."""
    },
    {
        "id": 4,
        "title": "Python Comments",
        "content": """Comments are lines in a program that are ignored by Python during execution.
They are used to explain what the code does, making it easier to read and maintain.

In Python, comments start with the # symbol:
# This prints a greeting
print("Hello, World!")

Comments help you remember the purpose of your code and explain it to others.
They improve readability and are essential when working on large programs or collaborating with other programmers."""
    },
    {
        "id": 5,
        "title": "Variables and Data Types",
        "content": """Variables are names that store data for later use.
They allow you to save information that can change or be used multiple times in a program.

To create a variable in Python, assign a value to a name using =:
name = "Alice"
age = 18

Python automatically determines the type of the variable:
- String (str): text values, e.g., "Hello"
- Integer (int): whole numbers, e.g., 12
- Float (float): decimal numbers, e.g., 12.5
- Boolean (bool): True or False

Understanding variables and data types is important because they store and organize the information your program needs to function."""
    },
    {
        "id": 6,
        "title": "Arithmetic Operators",
        "content": """Arithmetic operators allow you to perform calculations in Python.
They include:
+ for addition
- for subtraction
* for multiplication
/ for division
** for exponentiation (power)
% for modulus (remainder)

Example:
result = (8 + 2) * 3  # Output: 30

Python follows the standard order of operations (PEMDAS):
Parentheses → Exponents → Multiplication/Division → Addition/Subtraction

Arithmetic operators are fundamental for calculations, data analysis, and building algorithms."""
    },
    {
        "id": 7,
        "title": "Input Function",
        "content": """The input() function allows a program to receive data from the user.
When Python reaches input(), it waits for the user to type something and press Enter.

Example:
name = input("Enter your name: ")
print("Hello,", name)

All input is received as a string, but it can be converted to other types if needed.
The input() function makes programs interactive, allowing users to provide information or make choices."""
    },
    {
        "id": 8,
        "title": "F-string",
        "content": """An f-string (formatted string literal) allows you to include variables directly inside text output.

Syntax:
name = "Alice"
age = 19
print(f"My name is {name} and I am {age} years old.")

The variables inside {} are replaced with their current values when printed.
F-strings make it easier to format messages and combine text with variable data without complicated concatenation."""
    },
    {
        "id": 9,
        "title": "Conditional Statement",
        "content": """Conditional statements let a program make decisions based on conditions.

Python uses if, elif, and else:
score = 85
if score >= 75:
    print("You passed!")
else:
    print("You failed.")

The program checks the condition after if. If it is True, it runs the code under if; otherwise, it runs else.
Conditional statements allow your program to respond differently depending on user input or data."""
    },
    {
        "id": 10,
        "title": "Looping",
        "content": """Loops let a program repeat a block of code multiple times.
There are two main types:

1. for loop – repeats for a fixed number of times or over a sequence:
for i in range(5):
    print("Hello, World!")

2. while loop – repeats as long as a condition is True:
count = 0
while count < 5:
    print(count)
    count += 1

Loops are useful for automating repetitive tasks, processing lists of data, and creating efficient programs."""
    }
]

# Quiz Q.
quizzes = {
    3: [
        ("What does the print() function do in Python?",
         ["Displays output", "Takes input", "Adds numbers", "Stops code"], "Displays output"),
        ("What is the correct syntax for printing 'Hello'?",
         ["print(Hello)", "echo 'Hello'", "print('Hello')", "say('Hello')"], "print('Hello')"),
        ("Which symbol is used to enclose strings?", ["{}", "()", "[]", "'' or \"\""], "'' or \"\""),
        ("What type of function is print()?", ["Built-in", "User-defined", "External", "Custom"], "Built-in"),
        ("What will print(2 + 3) display?", ["2 + 3", "5", "23", "Error"], "5"),
    ],
    4: [
        ("What symbol starts a comment in Python?", ["//", "#", "--", "/*"], "#"),
        ("What do comments do?", ["Make code slower", "Explain code", "Run code", "Delete code"], "Explain code"),
        ("Which line is ignored by Python?", ["# print('Hello')", "print('Hello')", "input('Hello')", "None"],
         "# print('Hello')"),
        ("Why are comments useful?", ["To crash programs", "To explain code", "To shorten code", "To encrypt data"],
         "To explain code"),
        ("Which is a valid comment?", ["/* Comment */", "// Comment", "# Comment", "-- Comment"], "# Comment"),
    ],
    5: [
        ("What is a variable?", ["A fixed number", "A storage for data", "A math function", "A command"],
         "A storage for data"),
        ("Which symbol assigns a value to a variable?", ["=", "==", "+", ":"], "="),
        ("What type of data is 'Hello'?", ["int", "float", "str", "bool"], "str"),
        ("What is the data type of 12.5?", ["float", "int", "bool", "str"], "float"),
        ("What is True or False in Python?", ["int", "bool", "string", "operator"], "bool"),
    ],
    6: [
        ("Which operator adds two numbers?", ["-", "+", "*", "/"], "+"),
        ("What is 10 % 3?", ["3", "10", "1", "0"], "1"),
        ("Which operator divides numbers?", ["//", "/", "*", "%"], "/"),
        ("What operator is used for exponentiation?", ["**", "^", "//", "++"], "**"),
        ("What is the result of (8 + 2) * 3?", ["30", "32", "10", "24"], "30"),
    ],
    7: [
        ("What does input() do?", ["Displays text", "Takes user input", "Ends the program", "Creates variables"],
         "Takes user input"),
        ("What data type does input() return?", ["int", "str", "float", "bool"], "str"),
        ("What happens when you call input()?", ["Code pauses", "Code skips", "Code restarts", "Nothing"],
         "Code pauses"),
        ("What function displays user input?", ["show()", "print()", "output()", "display()"], "print()"),
        ("Which example is correct?", ["input('Enter name: ')", "ask('Enter name')", "in('Name')", "take('Name')"],
         "input('Enter name: ')"),
    ],
    8: [
        ("What is an f-string used for?", ["Math", "Formatting strings", "Loops", "Conditions"], "Formatting strings"),
        ("How do you start an f-string?", ["f'", "f()", "f[]", "format{}"], "f'"),
        ("What symbol encloses variables in f-strings?", ["()", "[]", "{}", "<>"], "{}"),
        ("f'Hello {name}' displays?", ["Literal text", "Variable value", "Error", "Empty string"], "Variable value"),
        ("Which is a valid f-string?", ["f'My age is {age}'", "f{age}", "f[age]", "f(age)"], "f'My age is {age}'"),
    ],
    9: [
        ("What keyword starts a condition?", ["if", "while", "for", "def"], "if"),
        ("What does else do?", ["Repeat code", "Handle false condition", "End loop", "Declare function"],
         "Handle false condition"),
        ("Which operator compares equality?", ["=", "==", "===", "!="], "=="),
        ("What is printed if score = 90 and if score >= 75: print('Pass')?", ["Fail", "Pass", "Error", "None"], "Pass"),
        ("What follows if?", ["A condition", "A loop", "A comment", "A variable"], "A condition"),
    ],
    10: [
        ("Which keyword starts a for loop?", ["loop", "repeat", "for", "while"], "for"),
        ("What does while loop do?", ["Runs until false", "Runs once", "Never runs", "Runs only for lists"],
         "Runs until false"),
        ("What function generates a sequence of numbers?", ["range()", "list()", "int()", "seq()"], "range()"),
        ("Which loop type iterates over sequences?", ["for", "if", "while", "def"], "for"),
        ("How many times will for i in range(5) loop?", ["4", "5", "6", "Infinite"], "5")
    ]
}

# Tracking scores
lesson_scores = {lesson["id"]: None for lesson in lessons}

# MAIN GUI
window = tk.Tk()
window.title("Python Interactive Tutorial")
window.geometry("1920x1080")
window.config(bg="#1B263B")

icon = PhotoImage(file='logo.png')
window.iconphoto(True, icon)
left_frame = tk.Frame(window, bg="#1B263B", width=300)
left_frame.pack(side="left", fill="y")


# Hover functions for the buttons ez
def on_enter(e):
    e.widget['bg'] = '#778DA9'

def on_leave(e):
    e.widget['bg'] = '#415A77'


# Prelims
tk.Label(left_frame, text="📘 Prelim Lessons", bg="#1B263B", fg="#4DA8DA", font=("Sans-serif", 18, "bold")).pack(pady=5)
for lesson in lessons[:6]:
    btn = tk.Button(left_frame, text=f"{lesson['id']}. {lesson['title']}", width=28, anchor="w",
                    bg="#415A77", fg="#E0E1DD" , font=("Sans-serif", 12, "bold"),
                    activebackground="#778DA9", command=lambda x=lesson: show_lesson(x))
    btn.pack(pady=3, padx=15)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# Midterms
tk.Label(left_frame, text="📘 Midterm Lessons", bg="#1B263B", fg="#4DA8DA", font=("Sans-serif", 18, "bold")).pack(pady=5)
for lesson in lessons[6:9]:
    btn = tk.Button(left_frame, text=f"{lesson['id']}. {lesson['title']}", width=28, anchor="w",
                    bg="#415A77", fg="#E0E1DD" ,font=("Sans-serif", 12, "bold"),
                    activebackground="#778DA9", command=lambda x=lesson: show_lesson(x))
    btn.pack(pady=3, padx=15)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# Finals
tk.Label(left_frame, text="📘 Final Lesson", bg="#1B263B", fg="#4DA8DA", font=("Sans-serif", 18, "bold")).pack(pady=5)
btn = tk.Button(left_frame, text=f"10. Looping", width=28, anchor="w",
                bg="#415A77",fg="#E0E1DD" , font=("Sans-serif", 12, "bold"),
                activebackground="#778DA9", command=lambda: show_lesson(lessons[9]))
btn.pack(pady=3, padx=15)
btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)


def exit_program():
    answer = messagebox.askyesno("Exit Confirmation", "Thank You For Learning with Us!\n\nDo you want to exit?")
    if answer:
        window.destroy()


tk.Button(left_frame, text="Exit", width=24, bg="#E63946", fg="white",
          font=("Sans-serif", 12, "bold"),
          command=lambda: exit_program()).pack(pady=12, padx=30)

# Right Frame
right_frame = tk.Frame(window, bg="#1B263B")
right_frame.pack(side="right", expand=True, fill="both")

right_title = tk.Label(right_frame, text="Select a Lesson", font=("Sans-serif", 32, "bold"), bg="#1B263B", fg="#bf9b30")
right_title.pack(pady=20)

right_content = tk.Message(right_frame, text="Click a lesson on the left to view its contents.", width=800,
                           font=("Sans-serif", 16), bg="#1B263B", fg="#ffbf00", justify="left")
right_content.pack(pady=10)

score_label = tk.Label(right_frame, text="", font=("Sans-serif", 16, "bold"), bg="#1B263B", fg="#ffbf00")
score_label.pack(pady=10)

button_frame = tk.Frame(right_frame, bg="#1B263B")
button_frame.pack(pady=3, padx=15)


# some Funcs

# this is for left frame brodie
def show_lesson(lesson):
    right_title.config(text=f"Lesson {lesson['id']}: {lesson['title']}")
    right_content.config(text=lesson["content"])
    score = lesson_scores[lesson["id"]]
    score_label.config(text=f"Score: {score}/5" if score is not None else "")

    for widget in button_frame.winfo_children():
        widget.destroy()

    if lesson["id"] >= 3:
        tk.Button(button_frame, text="Take Test", bg="#1B263B", fg="#E0E1DD", font=("Sans-serif", 16, "bold"),
                  command=lambda: start_quiz(lesson["id"])).pack(side="left", padx=10)


    tk.Button(button_frame, text="Back to Menu", bg="#1B263B",fg="#E0E1DD", font=("Sans-serif", 16),
              command=show_lesson_menu).pack(side="left", padx=10)


def show_lesson_menu():
    right_title.config(text="Select a Lesson")
    right_content.config(text="Click a lesson on the left to view its contents.")
    score_label.config(text="")
    for x in button_frame.winfo_children():
        x.destroy()


def start_quiz(lesson_id):
    quiz_window = tk.Toplevel(window)
    quiz_window.title(f"Lesson {lesson_id} Quiz")
    quiz_window.geometry("600x450")
    quiz_window.config(bg="#1B263B")

    quiz_data = random.sample(quizzes[lesson_id], len(quizzes[lesson_id]))
    question_index = [0]
    score = [0]
    answer_var = tk.StringVar()

    def show_question():
        q, options, correct = quiz_data[question_index[0]]
        random.shuffle(options)
        answer_var.set("")
        for widget in quiz_window.winfo_children():
            widget.destroy()

        tk.Label(quiz_window, text=f"Question {question_index[0] + 1} of {len(quiz_data)}",
                 font=("Sans-serif", 14, "bold"), bg="#1B263B",fg="#E0E1DD").pack(pady=5)
        tk.Label(quiz_window, text=q, font=("Sans-serif", 12), bg="#1B263B",fg="#E0E1DD", wraplength=400, justify="left").pack(pady=10)

        for opt in options:
            tk.Radiobutton(quiz_window, text=opt, variable=answer_var, value=opt,
                           font=("Sans-serif", 12), bg="#1B263B",fg="#E0E1DD").pack(anchor="w", padx=40)

        def submit():
            if answer_var.get() == "":
                messagebox.showwarning("No answer", "Please select an answer.")
                return
            if answer_var.get() == correct:
                score[0] += 1
            question_index[0] += 1
            if question_index[0] < len(quiz_data):
                show_question()
            else:
                lesson_scores[lesson_id] = score[0]
                messagebox.showinfo("Quiz Complete", f"You scored {score[0]}/{len(quiz_data)} on Lesson {lesson_id}!")
                quiz_window.destroy()
                show_lesson(next(l for l in lessons if l["id"] == lesson_id))

        tk.Button(quiz_window, text="Submit", bg="#1B263B",fg="#E0E1DD",
                  font=("Sans-serif", 12, "bold"), command=submit).pack(pady=20)

    show_question()


window.protocol("WM_DELETE_WINDOW", exit_program)
show_lesson_menu()
window.mainloop()
