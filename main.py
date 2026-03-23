import customtkinter as ctk
from login_page import LoginPage

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("WFH System Management")
        self.geometry("500x400")
        
        # စစချင်းမှာ Login Page ကို ပြသရန်
        self.show_login()

    def show_login(self):
        self.login_frame = LoginPage(self, on_login_success=self.show_dashboard)
        self.login_frame.pack(expand=True, fill="both")

    def show_dashboard(self):
        # Login အောင်မြင်ရင် Login frame ကို ဖျက်ပြီး Dashboard ပြရန်
        self.login_frame.destroy()
        
        # Dashboard UI
        self.dashboard_label = ctk.CTkLabel(self, text="Welcome to Dashboard!", font=("Arial", 24))
        self.dashboard_label.pack(pady=50)
        
        self.logout_btn = ctk.CTkButton(self, text="Logout", fg_color="red", command=self.logout)
        self.logout_btn.pack()

    def logout(self):
        self.dashboard_label.destroy()
        self.logout_btn.destroy()
        self.show_login()

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()