import tkinter as tk
from tkinter import scrolledtext
import datetime
import time

name = None

def send():
    global name
    user = entry.get().strip()
    if user == "":
        return

    display_message(user, "user")
    entry.delete(0, tk.END)

    root.after(500, bot_reply, user)  # typing delay


def bot_reply(user):
    global name
    user_lower = user.lower()

    display_message("Bot is typing...", "bot")

    root.after(1000, lambda: generate_response(user_lower))


def generate_response(user):
    global name

    chat_area.delete("end-2l", "end-1l")  # remove typing line

    if "my name is" in user:
        name = user.replace("my name is", "").strip()
        bot = f"Nice to meet you, {name}! 😊"

    elif "who am i" in user:
        bot = f"You are {name}" if name else "I don't know your name yet"

    elif "hi" in user or "hello" in user:
        bot = "Hey! 👋"

    elif "time" in user:
        bot = datetime.datetime.now().strftime("%H:%M:%S")

    elif "date" in user:
        bot = datetime.datetime.now().strftime("%d-%m-%Y")

    elif "bye" in user:
        bot = "Goodbye! 👋"

    else:
        bot = "Hmm... I didn't understand 🤔"

    display_message(bot, "bot")


def display_message(message, sender):
    timestamp = datetime.datetime.now().strftime("%H:%M")

    if sender == "user":
        chat_area.insert(tk.END, f"\nYou ({timestamp}): {message}\n", "user")
    else:
        chat_area.insert(tk.END, f"Bot ({timestamp}): {message}\n", "bot")

    chat_area.yview(tk.END)

    # save chat
    with open("chat_history.txt", "a") as f:
        f.write(f"{sender}: {message}\n")


# GUI
root = tk.Tk()
root.title("Advanced Chatbot")
root.geometry("400x550")
root.config(bg="#ece5dd")

chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 11))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

chat_area.tag_config("user", foreground="white", background="#25D366")
chat_area.tag_config("bot", foreground="black", background="#ffffff")

frame = tk.Frame(root, bg="#ece5dd")
frame.pack(pady=5)

entry = tk.Entry(frame, width=25, font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=5)

send_btn = tk.Button(frame, text="Send", command=send, bg="#075E54", fg="white")
send_btn.pack(side=tk.LEFT)

root.bind("<Return>", lambda event: send())

root.mainloop()