import tkinter as tk
from tkinter import messagebox
import random
import time
from playsound import playsound
import threading
import os

# ---------------- SOUNDS ----------------
CORRECT_SOUND = "ding.mp3"
WRONG_SOUND = "buzzer.mp3"
WIN_SOUND = "clap.wav"

# ---------------- RIDDLES ----------------
# Python riddles (50)
python_riddles = [
    ("I start with 'def', I hold instructions inside me, call me and I’ll run. Who am I?", "function"),
    ("I live inside [], I can grow, I can shrink, I can store many things. Who am I?", "list"),
    ("Without me your program cannot speak, I send text to the screen. Who am I?", "print"),
    ("I start with a #, the computer ignores me, but humans read me. Who am I?", "comment"),
    ("I never change, once I’m created I stay the same, you’ll find me in (). Who am I?", "tuple"),
    ("I live inside {}, I store key-value pairs, I’m used like a mini-database. Who am I?", "dictionary"),
    ("I am True or False, nothing in between. Who am I?", "boolean"),
    ("I help you repeat, again and again, until the condition fails. Who am I?", "loop"),
    ("I raise errors, I catch errors, I handle exceptions. Who am I?", "try-except"),
    ("I’m used to organize code, I contain functions and variables, you import me. Who am I?", "module"),
    ("I am used to take input from user in Python. Who am I?", "input"),
    ("I store multiple lines of text in triple quotes. Who am I?", "string"),
    ("I stop a loop immediately when I appear. Who am I?", "break"),
    ("I skip one step in loop and continue. Who am I?", "continue"),
    ("I return value from a function. Who am I?", "return"),
    ("I start counting from 0 in Python. Who am I?", "index"),
    ("I am used to install external packages. Who am I?", "pip"),
    ("I give you the length of a list. Who am I?", "len"),
    ("I generate numbers in sequence, often used in loops. Who am I?", "range"),
    ("I am Python’s package manager for environments. Who am I?", "virtualenv"),
    ("I check conditions to decide actions. Who am I?", "if"),
    ("I repeat actions while a condition is true. Who am I?", "while"),
    ("I run a loop a fixed number of times. Who am I?", "for"),
    ("I create new objects using a blueprint. Who am I?", "class"),
    ("I store temporary data in functions. Who am I?", "variable"),
    ("I remove spaces from text. Who am I?", "strip"),
    ("I convert text to uppercase or lowercase. Who am I?", "case"),
    ("I join strings together. Who am I?", "concatenate"),
    ("I split strings into pieces. Who am I?", "split"),
    ("I convert text to numbers. Who am I?", "int"),
    ("I convert numbers to text. Who am I?", "str"),
    ("I handle missing data gracefully. Who am I?", "exception"),
    ("I run a piece of code only once. Who am I?", "main"),
    ("I compare values to make decisions. Who am I?", "comparison"),
    ("I check membership inside lists or strings. Who am I?", "in"),
    ("I create a new empty set. Who am I?", "set"),
    ("I remove duplicates from lists. Who am I?", "set"),
    ("I combine elements in order. Who am I?", "zip"),
    ("I check type of data. Who am I?", "type"),
    ("I convert values between types. Who am I?", "cast"),
    ("I pause code execution for a while. Who am I?", "sleep"),
    ("I generate random numbers. Who am I?", "random"),
    ("I open files to read or write. Who am I?", "open"),
    ("I close files after use. Who am I?", "close"),
    ("I write text to files. Who am I?", "write"),
    ("I read text from files. Who am I?", "read"),
    ("I create lists using conditions. Who am I?", "list comprehension"),
    ("I help organize large projects. Who am I?", "module"),
    ("I combine multiple modules into one. Who am I?", "package"),
    ("I handle command-line arguments. Who am I?", "sys"),
    ("I measure time intervals. Who am I?", "time"),
]

# HTML riddles (50)
html_riddles = [
    ("I’m not a heading, not a paragraph, but click me and I’ll take you somewhere else. Who am I?", "a"),
    ("I can show you a picture, but I don’t speak, give me a src and I’ll display it. Who am I?", "img"),
    ("I am the form’s little secret, type me as password, and stars will hide what you type. Who am I?", "input"),
    ("I make your text bold, strong, and louder. Who am I?", "b"),
    ("I divide the page into sections, invisible but strong. Who am I?", "div"),
    ("I give meaning to words, I am the top of a page. Who am I?", "h1"),
    ("I can list items, in bullets or numbers. Who am I?", "ul"),
    ("I tell the browser this is an HTML document, I come first. Who am I?", "!doctype"),
    ("I link stylesheets, scripts, or icons, I live in head. Who am I?", "link"),
    ("I create forms, buttons, and inputs, I hold user data. Who am I?", "form"),
    ("I create a new row in a table. Who am I?", "tr"),
    ("I create a new cell in a table row. Who am I?", "td"),
    ("I give alternative text for an image. Who am I?", "alt"),
    ("I refresh or redirect page using http-equiv. Who am I?", "meta"),
    ("I provide a line break. Who am I?", "br"),
    ("I display content in italic. Who am I?", "i"),
    ("I add captions for images or figures. Who am I?", "figcaption"),
    ("I embed a video into webpage. Who am I?", "video"),
    ("I create a clickable button. Who am I?", "button"),
    ("I add JavaScript to webpage. Who am I?", "script"),
    ("I display headings smaller than h1. Who am I?", "h2"),
    ("I display headings smaller than h2. Who am I?", "h3"),
    ("I display headings smaller than h3. Who am I?", "h4"),
    ("I display headings smaller than h4. Who am I?", "h5"),
    ("I display headings smaller than h5. Who am I?", "h6"),
    ("I create paragraph text. Who am I?", "p"),
    ("I create an ordered list. Who am I?", "ol"),
    ("I create a table. Who am I?", "table"),
    ("I create a table header. Who am I?", "th"),
    ("I create a table body. Who am I?", "tbody"),
    ("I create a table footer. Who am I?", "tfoot"),
    ("I create a division for layout. Who am I?", "section"),
    ("I wrap content with navigation links. Who am I?", "nav"),
    ("I wrap footer content. Who am I?", "footer"),
    ("I wrap header content. Who am I?", "header"),
    ("I define main content. Who am I?", "main"),
    ("I group form elements. Who am I?", "fieldset"),
    ("I provide label for form input. Who am I?", "label"),
    ("I let users choose options from a list. Who am I?", "select"),
    ("I define each option inside select. Who am I?", "option"),
    ("I create a text area for input. Who am I?", "textarea"),
    ("I create a checkbox. Who am I?", "checkbox"),
    ("I create radio buttons. Who am I?", "radio"),
    ("I add line breaks. Who am I?", "br"),
    ("I link to email. Who am I?", "mailto"),
    ("I add audio content. Who am I?", "audio"),
    ("I add captions to audio/video. Who am I?", "track"),
    ("I embed content from other sites. Who am I?", "iframe"),
    ("I mark important text. Who am I?", "strong"),
    ("I mark emphasized text. Who am I?", "em"),
    ("I create a horizontal line. Who am I?", "hr"),
]

# CSS riddles (50)
css_riddles = [
    ("I paint the words in red, blue, or green, without me all text looks plain. Who am I?", "color"),
    ("I push others away, but I never touch them inside, outside me lies empty space. Who am I?", "margin"),
    ("I control the inner space, between content and border. Who am I?", "padding"),
    ("I change how letters look, bold, italic, underline. Who am I?", "font-style"),
    ("I make elements invisible, but they still exist in code. Who am I?", "visibility"),
    ("I change size of text, small or huge. Who am I?", "font-size"),
    ("I make background beautiful, plain or image. Who am I?", "background"),
    ("I can float elements left or right, changing layouts. Who am I?", "float"),
    ("I decide whether box, inline or flex. Who am I?", "display"),
    ("I control speed of changes, smooth like animation. Who am I?", "transition"),
    ("I make corners round. Who am I?", "border-radius"),
    ("I add shadow behind text or box. Who am I?", "box-shadow"),
    ("I position elements absolutely, relatively, or fixed. Who am I?", "position"),
    ("I make elements move smoothly with steps. Who am I?", "animation"),
    ("I change layout into rows or columns, better than float. Who am I?", "flexbox"),
    ("I change z-order, what’s above or below. Who am I?", "z-index"),
    ("I control overflow content, hidden or scroll. Who am I?", "overflow"),
    ("I apply multiple styles to same element. Who am I?", "class"),
    ("I apply style to only one element, uniquely. Who am I?", "id"),
    ("I load custom fonts into website. Who am I?", "@font-face"),
    ("I make text bold. Who am I?", "font-weight"),
    ("I make text italic. Who am I?", "font-style"),
    ("I underline text. Who am I?", "text-decoration"),
    ("I align text left, right, center. Who am I?", "text-align"),
    ("I add space between letters. Who am I?", "letter-spacing"),
    ("I add space between words. Who am I?", "word-spacing"),
    ("I transform text uppercase, lowercase. Who am I?", "text-transform"),
    ("I change cursor when hovering. Who am I?", "cursor"),
    ("I change opacity/transparency. Who am I?", "opacity"),
    ("I animate elements. Who am I?", "keyframes"),
    ("I set min/max height or width. Who am I?", "min-width"),
    ("I set min/max height or width. Who am I?", "max-width"),
    ("I define grid layout. Who am I?", "grid"),
    ("I define grid rows and columns. Who am I?", "grid-template"),
    ("I align items inside flex. Who am I?", "align-items"),
    ("I justify items inside flex. Who am I?", "justify-content"),
    ("I position sticky element. Who am I?", "sticky"),
    ("I change background color gradually. Who am I?", "gradient"),
    ("I add borders. Who am I?", "border"),
    ("I round only specific corners. Who am I?", "border-top-left-radius"),
    ("I round only specific corners. Who am I?", "border-top-right-radius"),
    ("I round only specific corners. Who am I?", "border-bottom-left-radius"),
    ("I round only specific corners. Who am I?", "border-bottom-right-radius"),
    ("I control float. Who am I?", "clear"),
    ("I set element visibility. Who am I?", "display"),
    ("I set width/height in % or px. Who am I?", "size"),
    ("I make responsive layouts. Who am I?", "media queries"),
    ("I apply shadows. Who am I?", "text-shadow"),
    ("I apply background shadows. Who am I?", "box-shadow"),
    ("I set z-index. Who am I?", "z-index"),
]



# ---------------- UTILITY FUNCTIONS ----------------
def play_sound(path):
    if os.path.exists(path):
        threading.Thread(target=playsound, args=(path,), daemon=True).start()

def shake_window(window):
    try:
        x = window.winfo_x()
        y = window.winfo_y()
        for _ in range(5):
            window.geometry(f"+{x+10}+{y}")
            window.update()
            time.sleep(0.05)
            window.geometry(f"+{x-10}+{y}")
            window.update()
            time.sleep(0.05)
        window.geometry(f"+{x}+{y}")
    except tk.TclError:
        pass

# ---------------- GAME CLASS ----------------
class RiddleMasterGame:

    def __init__(self, root):
        self.root = root
        self.root.title("🧩 Riddle Master Game 🧩")
        self.root.state("zoomed")
        self.root.configure(bg="#0a0a0a")

        self.score = 0
        self.q_index = 0
        self.selected_category = None
        self.current_questions = []
        self.timer_id = None

        self.canvas = tk.Canvas(self.root, bg="#0a0a0a", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.title_label = tk.Label(self.root, text="🧩 Riddle Master 🧩", font=("Comic Sans MS",36,"bold"), bg="#0a0a0a", fg="#00ffff")
        self.title_label.place(relx=0.5, rely=0.1, anchor="center")

        self.score_label = tk.Label(self.root, text=f"Score: {self.score}", font=("Arial",20,"bold"), bg="#0a0a0a", fg="#ffff00")
        self.score_label.place(relx=0.9, rely=0.05, anchor="center")

        self.timer_label = tk.Label(self.root, text="", font=("Arial",20,"bold"), bg="#0a0a0a", fg="#ff3333")
        self.timer_label.place(relx=0.1, rely=0.05, anchor="center")

        self.setup_category_selection()

    def setup_category_selection(self):
        self.category_label = tk.Label(self.root, text="Select a category to start:", font=("Arial",24), bg="#0a0a0a", fg="white")
        self.category_label.place(relx=0.5, rely=0.25, anchor="center")

        self.python_btn = tk.Button(self.root, text="Python", font=("Arial",20,"bold"), bg="#28a745", fg="white", width=12, command=lambda: self.select_category("Python"))
        self.python_btn.place(relx=0.3, rely=0.35, anchor="center")

        self.html_btn = tk.Button(self.root, text="HTML", font=("Arial",20,"bold"), bg="#007bff", fg="white", width=12, command=lambda: self.select_category("HTML"))
        self.html_btn.place(relx=0.5, rely=0.35, anchor="center")

        self.css_btn = tk.Button(self.root, text="CSS", font=("Arial",20,"bold"), bg="#6f42c1", fg="white", width=12, command=lambda: self.select_category("CSS"))
        self.css_btn.place(relx=0.7, rely=0.35, anchor="center")

    def select_category(self, category):
        self.selected_category = category
        if category=="Python":
            self.current_questions = random.sample(python_riddles,6)
        elif category=="HTML":
            self.current_questions = random.sample(html_riddles,6)
        else:
            self.current_questions = random.sample(css_riddles,6)

        # Remove category buttons
        self.category_label.destroy()
        self.python_btn.destroy()
        self.html_btn.destroy()
        self.css_btn.destroy()

        self.setup_question_interface()

    def setup_question_interface(self):
        self.question_label = tk.Label(self.root, text="", font=("Arial",26,"bold"), bg="#0a0a0a", fg="white", wraplength=1000, justify="center")
        self.question_label.place(relx=0.5, rely=0.25, anchor="center")

        self.answer_entry = tk.Entry(self.root, font=("Arial",20), justify="center")
        self.answer_entry.place(relx=0.5, rely=0.45, anchor="center", width=400)

        self.submit_btn = tk.Button(self.root, text="Submit", font=("Arial",18,"bold"), bg="#28a745", fg="white", command=self.check_answer)
        self.submit_btn.place(relx=0.5, rely=0.55, anchor="center", width=150)

        self.load_question()

    def load_question(self):
        if self.q_index < len(self.current_questions):
            q,a = self.current_questions[self.q_index]
            self.current_answer = a.lower()
            self.question_label.config(text=f"Q{self.q_index+1}: {q}")
            self.answer_entry.delete(0, tk.END)
            self.time_left = 15
            if self.timer_id:
                self.root.after_cancel(self.timer_id)
            self.update_timer()
        else:
            self.show_summary()

    def update_timer(self):
        if self.time_left > 0:
            self.timer_label.config(text=f"Time Left: {self.time_left}s")
            self.time_left -= 1
            self.timer_id = self.root.after(1000,self.update_timer)
        else:
            play_sound(WRONG_SOUND)
            shake_window(self.root)
            self.flash_bg("red")
            messagebox.showerror("Time's up!",f"⏰ You did not answer in time!\nCorrect: {self.current_answer}")
            self.q_index += 1
            self.load_question()

    def flash_bg(self,color):
        orig = self.canvas['bg']
        self.canvas['bg'] = color
        self.root.update()
        self.root.after(300, lambda: self.canvas.config(bg=orig))

    def check_answer(self):
        user_ans = self.answer_entry.get().strip().lower()
        if user_ans == self.current_answer:
            self.score +=1
            self.score_label.config(text=f"Score: {self.score}")
            play_sound(CORRECT_SOUND)
            self.flash_bg("green")
        else:
            play_sound(WRONG_SOUND)
            shake_window(self.root)
            self.flash_bg("red")
            messagebox.showerror("Incorrect",f"❌ Wrong! Correct answer: {self.current_answer}")
        self.q_index +=1
        self.load_question()

    def show_summary(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)

        # Hide question interface
        self.question_label.destroy()
        self.answer_entry.destroy()
        self.submit_btn.destroy()
        self.timer_label.destroy()

        # Full-screen summary
        summary_canvas = tk.Canvas(self.root, bg="#222222", highlightthickness=0)
        summary_canvas.pack(fill="both", expand=True)

        # Colorful background animation
        colors = ["#ff4d4d", "#4dff4d", "#4d4dff", "#ffff4d", "#ff4dff"]
        def animate_bg(i=0):
            summary_canvas.config(bg=colors[i%len(colors)])
            self.root.after(500, lambda: animate_bg(i+1))
        animate_bg()

        msg_text = f"🏆 Your Score: {self.score}/6 🏆\n\n"
        if self.score >=4:
            msg_text += "Excellent! You did great!"
            play_sound(WIN_SOUND)
        else:
            msg_text += "Keep practicing to improve!"

        summary_label = tk.Label(summary_canvas, text=msg_text, font=("Comic Sans MS",36,"bold"), bg="#222222", fg="white", justify="center")
        summary_label.place(relx=0.5, rely=0.4, anchor="center")

        quit_btn = tk.Button(summary_canvas, text="Quit", font=("Arial",24,"bold"), bg="#dc3545", fg="white", width=12, command=self.root.destroy)
        quit_btn.place(relx=0.4, rely=0.7, anchor="center")

        new_btn = tk.Button(summary_canvas, text="New Game", font=("Arial",24,"bold"), bg="#28a745", fg="white", width=12, command=self.restart_game)
        new_btn.place(relx=0.6, rely=0.7, anchor="center")

    def restart_game(self):
        # Destroy all widgets and reinitialize
        for widget in self.root.winfo_children():
            widget.destroy()
        self.__init__(self.root)

# ---------------- RUN ----------------
if __name__=="__main__":
    root = tk.Tk()
    app = RiddleMasterGame(root)
    root.mainloop()
