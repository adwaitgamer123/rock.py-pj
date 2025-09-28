import tkinter as tk
from tkinter import messagebox
import random


def determine_winner(user_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)
    
  
    computer_label.config(text=f"Computer chose: {computer_choice}")
    
 
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"
    
   
    result_label.config(text=result)

def user_choice(choice):
    determine_winner(choice)

root = tk.Tk()
root.title("Rock Paper Scissors Game")


instruction_label = tk.Label(root, text="Choose Rock, Paper, or Scissors:", font=("Arial", 14))
instruction_label.pack(pady=10)


rock_button = tk.Button(root, text="Rock", font=("Arial", 12), width=10, command=lambda: user_choice("Rock"))
rock_button.pack(pady=5)

paper_button = tk.Button(root, text="Paper", font=("Arial", 12), width=10, command=lambda: user_choice("Paper"))
paper_button.pack(pady=5)

scissors_button = tk.Button(root, text="Scissors", font=("Arial", 12), width=10, command=lambda: user_choice("Scissors"))
scissors_button.pack(pady=5)


computer_label = tk.Label(root, text="Computer chose: ", font=("Arial", 12))
computer_label.pack(pady=10)


result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=10)


root.mainloop()

