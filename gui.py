import customtkinter as ctk
from chatbot import get_bot_response

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class ChatBotGUI:
    def __init__(self, master):
        self.master = master
        master.title("Educational ChatBot")
        master.geometry("500x600")
        master.resizable(False, False)

        # ===== Chat Frame =====
        self.chat_frame = ctk.CTkFrame(master)
        self.chat_frame.pack(padx=10, pady=10, fill="both", expand=True)

        self.chat_log = ctk.CTkTextbox(
            self.chat_frame, corner_radius=10
        )
        self.chat_log.pack(fill="both", expand=True)
        self.chat_log.configure(state="disabled")

        # ===== Input Frame =====
        self.input_frame = ctk.CTkFrame(master)
        self.input_frame.pack(padx=10, pady=(0, 10), fill="x")

        self.entry_box = ctk.CTkEntry(
            self.input_frame, placeholder_text="Type your message here..."
        )
        self.entry_box.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.entry_box.bind("<Return>", self.send_message)

        self.send_button = ctk.CTkButton(
            self.input_frame, text="Send", width=80, command=self.send_message
        )
        self.send_button.pack(side="right")

        # ===== Bottom Frame =====
        self.bottom_frame = ctk.CTkFrame(master, fg_color="transparent")
        self.bottom_frame.pack(padx=10, pady=(0, 10), fill="x")

        self.theme_button = ctk.CTkButton(
            self.bottom_frame, text="Toggle Theme", command=self.toggle_theme
        )
        self.theme_button.pack(pady=5)

        # Welcome Message
        self.show_welcome_message()


    def show_welcome_message(self):
        welcome_message = (
            "Hello! I am your educational ChatBot \n"
            "Available commands:\n"
            "- hello / hi\n"
            "- help\n"
            "- hours\n"
            "- price\n"
            "- exit\n\n"
        )
        self.update_chat(f"ChatBot: {welcome_message}")

    def send_message(self, event=None):
        user_input = self.entry_box.get()
        if user_input.strip() == "":
            return
        
        self.update_chat(f"You: {user_input}\n")
        self.entry_box.delete(0, ctk.END)

        if user_input.lower() == "exit":
            self.update_chat("ChatBot: Goodbye! Have a great day!\n")
            self.master.quit()
            return
        
        bot_response = get_bot_response(user_input)
        self.update_chat(f"ChatBot: {bot_response}\n")

    def toggle_theme(self):
        current = ctk.get_appearance_mode()
        if current == "Light":
            ctk.set_appearance_mode("Dark")
        else:
            ctk.set_appearance_mode("Light")

    def update_chat(self, message):
        self.chat_log.configure(state='normal')
        self.chat_log.insert(ctk.END, message)
        self.chat_log.configure(state='disabled')
        self.chat_log.see(ctk.END)