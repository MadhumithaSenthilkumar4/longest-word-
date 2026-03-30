import tkinter as tk
from tkinter import messagebox

def find_longest_word():
    sentence = entry.get()
    words = sentence.split()  
    longest_word = max(words, key=len)  
    messagebox.showinfo("Result", f"Longest word: {longest_word}")


root = tk.Tk()
root.title("Find Longest Word")
root.configure(bg="#e0f7fa")

tk.Label(root, text="Enter a sentence:",font=("Times New Roman",25),bg="pink",fg="black").pack(pady=5)
entry = tk.Entry(root, width=35,fg="navy blue",font=("Times New Roman",23))
entry.pack(pady=5)


btn = tk.Button(root, text="Find Longest Word", command=find_longest_word,bg="light green",font=("Times New Roman",19))
btn.pack(pady=50)


root.mainloop()