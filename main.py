import customtkinter as ctk
from gui import ChatBotGUI

if __name__ == "__main__":
    root = ctk.CTk()
    app = ChatBotGUI(root)
    root.mainloop()
