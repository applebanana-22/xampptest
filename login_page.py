import customtkinter as ctk
from tkinter import messagebox
from database import get_connection

class LoginPage(ctk.CTkFrame):
    def __init__(self, master, on_login_success):
        super().__init__(master)
        self.on_login_success = on_login_success
        
        # UI Elements
        ctk.CTkLabel(self, text="WFH LOGIN", font=("Arial", 20, "bold")).pack(pady=20)
        
        self.username_entry = ctk.CTkEntry(self, placeholder_text="Username", width=200)
        self.username_entry.pack(pady=10)
        
        self.password_entry = ctk.CTkEntry(self, placeholder_text="Password", show="*", width=200)
        self.password_entry.pack(pady=10)
        
        self.login_btn = ctk.CTkButton(self, text="Login", command=self.login_logic)
        self.login_btn.pack(pady=20)

    def login_logic(self):
        user = self.username_entry.get()
        pw = self.password_entry.get()
        
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            query = "SELECT * FROM users WHERE username = %s AND password = %s"
            cursor.execute(query, (user, pw))
            result = cursor.fetchone()
            
            if result:
                messagebox.showinfo("Success", "Login အောင်မြင်ပါသည်!")
                self.on_login_success() # Main app ကို အကြောင်းကြားရန်
            else:
                messagebox.showerror("Error", "Username သို့မဟုတ် Password မှားယွင်းနေပါသည်။")
            conn.close()