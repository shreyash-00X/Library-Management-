import customtkinter as ctk
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter.filedialog import askopenfilename as askfile
import tkinter.messagebox as msg
import random


def open_file():
    global data_file
    data_file = askfile()


def key_panel():
    key_main_frame = ctk.CTkFrame(main_frame, fg_color= '#212121', corner_radius= 0)
    key_main_frame.pack(side = 'left', anchor = 'w', fill = 'y')

    key_frame = ctk.CTkFrame(key_main_frame, fg_color = '#373737',
                        width = 300, height = 350, corner_radius = 10)
    key_frame.pack(side = 'top', anchor = 'w', fill = 'y',
              pady = 20, padx = 20)

    # Data Lables | Buttons
    # head
    key_head = ctk.CTkLabel(key_frame, text = "Options",
                            fg_color = "#ffffff",text_color= 'black', width = 300, corner_radius = 10)
    key_head.pack(fill = 'x')

    row1 = ctk.CTkFrame(key_frame, fg_color="transparent")
    row2 = ctk.CTkFrame(key_frame, fg_color="transparent")

    row1.pack(fill="x", expand=True)
    row2.pack(fill="x", expand=True)

    add_key = ctk.CTkButton(row1, text = "Add Book", command= add_book)
    lend_key = ctk.CTkButton(row1, text = "Issue Book", command = book_issued)
    submit_key = ctk.CTkButton(row2, text = 'Return Book', command= return_book)
    some_key = ctk.CTkButton(row2, text = "Users", command = user)

    add_key.pack(side="left", expand=True, fill="x", padx=6, pady=6)
    lend_key.pack(side="left", expand=True, fill="x", padx=6, pady=6)

    submit_key.pack(side="left", expand=True, fill="x", padx=6, pady=6)
    some_key.pack(side="left", expand=True, fill="x", padx=6, pady=6)

    analyse_da = ctk.CTkButton(key_frame, text = "Show plots", command= plott.plotting)
    analyse_da.pack(expand = True, fill = 'x', padx = 10, pady = 3)

    terminal_frame = ctk.CTkFrame(key_main_frame, fg_color= '#333333')
    terminal_frame.pack()
    
    terminal_label = ctk.CTkLabel(terminal_frame, text = "Terminal", width = 200, 
                                corner_radius= 10)
    terminal_label.pack()

    global terminal_block
    terminal_block = ctk.CTkTextbox(terminal_frame, width = 280, height = 250,
                                    fg_color= "black", text_color= "lime",
                                    font= ("Consolas", 12), wrap= "word")
    terminal_block.pack(padx = 8, pady = 10)

    terminal_block.bind("<Return>", plott.handle_enter)


def add_book():
    DashPanel()

    # Heading

    heading = ctk.CTkLabel(dashboard, text="Add Book", fg_color= 'black', text_color= 'white', corner_radius= 12)
    heading.pack(padx = 20, pady = 20, fill = 'x')

    # Main Frame for add pop up

    add_main_frame = ctk.CTkFrame(dashboard, fg_color = "#282828")
    add_main_frame.pack(fill = "both", pady = 20, padx = 20)

    sub_frame = ctk.CTkFrame(add_main_frame, fg_color= "#363636", corner_radius= 12)
    sub_frame.pack(fill = 'both', padx= 20, pady = 20)

    sub_frame.grid_columnconfigure(0, weight= 0)
    sub_frame.grid_columnconfigure(1, weight= 1)

    # Pair one | name | code
    book_name_label = ctk.CTkLabel(sub_frame, text = "Book Name")
    book_name_label.grid(row=0, column=0, padx = (10, 0), pady= 15, sticky= 'e')
    book_name_entry = ctk.CTkEntry(sub_frame, border_width=1)
    book_name_entry.grid(row = 0, column = 1, padx = (60, 10), pady= 15, sticky= 'ew')
    
    book_code_label = ctk.CTkLabel(sub_frame, text = "Book Code")
    book_code_label.grid(row= 1, column = 0, padx = (10, 0), pady= 15, sticky = 'e')
    book_code_entry = ctk.CTkEntry(sub_frame, border_width=1)
    book_code_entry.grid(row= 1, column = 1, padx = (60, 10), pady= 15, sticky = 'ew')

    # Pair Two | Type | Published year

    book_type_label = ctk.CTkLabel(sub_frame, text = "Book Type")
    book_type_label.grid(row= 2, column = 0, padx = (10, 0), pady= 15, sticky = 'e')
    book_type_entry = ctk.CTkEntry(sub_frame, border_width=1)
    book_type_entry.grid(row= 2, column = 1, padx = (60,10), pady= 15, sticky= 'ew')
    
    publish_label = ctk.CTkLabel(sub_frame, text = "Year of Publish")
    publish_label.grid(row= 3, column = 0, padx = (10, 0), pady= 15, sticky= 'e')
    publish_entry = ctk.CTkEntry(sub_frame, border_width=1)
    publish_entry.grid(row= 3, column = 1, padx = (60, 10), pady= 15, sticky= 'ew')
    
    # Pair Three | Author | Purchased

    publisher_label = ctk.CTkLabel(sub_frame, text = "Publisher")
    publisher_label.grid(row= 4, column = 0, padx = (10, 0), pady= 15, sticky= 'e')
    publisher_entry = ctk.CTkEntry(sub_frame, border_width=1)
    publisher_entry.grid(row= 4, column = 1, padx = (60, 10), pady= 15, sticky= 'ew')
    
    price_label = ctk.CTkLabel(sub_frame, text = "Book price")
    price_label.grid(row= 5, column = 0, padx = (10, 0), pady= 15, sticky= 'e')
    price_entry = ctk.CTkEntry(sub_frame, border_width=1)
    price_entry.grid(row= 5, column = 1, padx = (60, 10), pady= 15, sticky= 'ew')

    piece_label = ctk.CTkLabel(sub_frame, text = "Book count(s)")
    piece_label.grid(row= 6, column = 0, padx = (10, 0), pady= 15, sticky= 'e')
    piece_entry = ctk.CTkEntry(sub_frame, border_width=1)
    piece_entry.grid(row= 6, column = 1, padx = (60, 10), pady= 15, sticky= 'ew')

    # Pair of submit button function | button 

    def submit():

        #   Data
        book_name = book_name_entry.get().strip()
        book_code = book_code_entry.get().strip()
        try:
            book_code = int(book_code)
        except ValueError:
            msg.showerror("Client-Error | Input", "Invalid input! Enter a valid code")
            return
        book_type = book_type_entry.get().strip()
        publish = publish_entry.get().strip()
        publisher = publisher_entry.get().strip()
        price = price_entry.get().strip()
        try:
            price = int(price)
        except ValueError:
            msg.showerror("Client-Error | Input", "Invalid input! Enter a valid price")
            return
        book_piece = piece_entry.get().strip()

        try:  
            # Check
            if not book_name and not book_code and not book_type and not publish and not publisher and not price and not book_piece:
                msg.showerror("Input Error", "Book name not found!")
                return
            # Adding book
            else:
                with open("Book_data.csv", 'a') as file:
                    file.write(f"\n{book_name},{book_code},{book_type},{publish},{publisher},{price},{book_piece}")
                msg.showinfo("Client | Add","Book added successfully!")
        except Exception as e:
            msg.showerror("TypeError", "Please enter a valid price unit(s).")
            return

    # Button for adding book | Packed      
    submit = ctk.CTkButton(dashboard, text="Submit", fg_color= "#06BD00", hover_color= "grey",
                           command= submit)
    submit.pack()
        
user_window = None
def user():
    global user_window
    if user_window is not None and user_window.winfo_exists():
        user_window.lift()
        return
    
    try:
        user_window = ctk.CTkToplevel(root)
        user_window.title("User Window | Login")
        user_window.geometry("400x450")
        user_window.resizable(False, False)


        main_frame = ctk.CTkFrame(user_window, corner_radius= 12, fg_color= "#272727")
        main_frame.pack(fill = 'both', expand = True)

        center_frame  = ctk.CTkFrame(main_frame, corner_radius= 12, fg_color= "#191919", width = 300)
        center_frame.pack(anchor = "center", pady = 50)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        def login():
            # Clearing the window to show new widgets
            user_window.title("User Window | Register")
            for widget in center_frame.winfo_children():
                widget.destroy()
            
            login_label = ctk.CTkLabel(center_frame, text = 'Login', font = ("arial", 18), text_color = "#ffffff")
            login_label.pack(padx = (20, 220), pady = (30, 40))

            usernme_label = ctk.CTkLabel(center_frame, text = "Username", font = ("helvetica", 12), 
                                        text_color= 'white')
            usernme_label.pack(padx = (20, 200))
            username_entry = ctk.CTkEntry(center_frame, width = 250, border_width= 0)
            username_entry.pack(padx = (20, 30), pady = (2, 5))

            password_label= ctk.CTkLabel(center_frame, text = "Password", font = ("helvetica", 12),
                                        text_color= 'white')
            password_label.pack(padx = (20, 200), pady = (5, 0))
            password_entry = ctk.CTkEntry(center_frame, width = 250, border_width= 0)
            password_entry.pack(padx = (20, 30), pady = (2, 1))

            underline_font = ctk.CTkFont('arial', size= 12, underline= True)
            register_button = ctk.CTkButton(center_frame, text = "Don't have any account? Register.",
                                            font = (underline_font), text_color= 'blue', border_width= 0,
                                            fg_color= '#191919', hover_color= '#191919', command= register)
            register_button.pack(pady = (1, 15), padx = (0, 70))
            register_button.configure(cursor= "hand2")

            submit = ctk.CTkButton(center_frame, text= "Login", border_width= 0, font = ('helvetica', 13),
                                    width= 200)
            submit.pack(pady = (2, 15))

        
        def user_login():
            print(2)
        
        
        def register():
            # Clearing the window to show new widgets
            user_window.title("User Window | Register")
            for widget in center_frame.winfo_children():
                widget.destroy()

            # Main register widgets
            # Important global variables
            global reg_username_entry, reg_password_entry

            register_label = ctk.CTkLabel(center_frame, text = 'Register', font = ("arial", 18), text_color = "#ffffff")
            register_label.pack(padx = (20, 220), pady = (30, 40))

            # Main widgets
            reg_usernme_label = ctk.CTkLabel(center_frame, text = "Username", font = ("helvetica", 12), 
                                        text_color= 'white')
            reg_usernme_label.pack(padx = (20, 200))
            reg_username_entry = ctk.CTkEntry(center_frame, width = 250, border_width= 0)
            reg_username_entry.pack(padx = (20, 30), pady = (2, 5))

            reg_password_label= ctk.CTkLabel(center_frame, text = "Password", font = ("helvetica", 12),
                                        text_color= 'white')
            reg_password_label.pack(padx = (20, 200), pady = (5, 0))
            reg_password_entry = ctk.CTkEntry(center_frame, width = 250, border_width= 0)
            reg_password_entry.pack(padx = (20, 30), pady = (2, 1))

            conf_password_label= ctk.CTkLabel(center_frame, text = "Confirm Password", font = ("helvetica", 12),
                                        text_color= 'white')
            conf_password_label.pack(padx = (40, 180), pady = (5, 0))
            conf_password_entry = ctk.CTkEntry(center_frame, width = 250, border_width= 0)
            conf_password_entry.pack(padx = (20, 30), pady = (2, 1))

            underline_font = ctk.CTkFont('arial', size= 12, underline= True)
            login_button = ctk.CTkButton(center_frame, text = "Already have any account? Login.",
                                            font = (underline_font), text_color= 'blue', border_width= 0,
                                            fg_color= '#191919', hover_color= '#191919', command= login)
            login_button.pack(pady = (1, 15), padx = (0, 70))
            login_button.configure(cursor= "hand2")

            submit = ctk.CTkButton(center_frame, text= "Register", border_width= 0, font = ('helvetica', 13),
                                    width= 200, command = register_user)
            submit.pack(pady = (2, 15))

        # Creating or updating file | txt | csv | DB
        def register_user():
            username = reg_username_entry.get().strip()
            password = reg_password_entry.get().strip()

            if not username or not password:
                msg.showerror("Empty input", "Creditendials can't be empty.")
                return
        
            try:
                with open("users.txt", "r") as file:
                    for check in file:
                        saved_username = check.strip().split(",")[0]
                        if saved_username == username:
                            msg.showerror("Existing username", "Please choose another username!")
                            return

                with open("users.txt", "a") as file:
                    file.write(f"{username},{password}\n")

            except FileNotFoundError:
                with open("users.txt", "w") as file:
                    file.write(f"{username},{password}\n")
            login()


        # User start-up
        login()


    except Exception:
        msg.showwarning("Unavailable","Something went wrong!")
        return
    

def book_issued():
    DashPanel()

    # Main Frame fro lend menu
    lend_main_frame = ctk.CTkFrame(dashboard, fg_color= '#282828')
    lend_main_frame.pack(fill = 'both', expand = True)

    head = ctk.CTkLabel(lend_main_frame, text = "Dashboard | Book Lending", fg_color= "black", corner_radius=15)
    head.pack(fill = 'x', padx = 12, pady = 10)

    # widgets
    sub_frame = ctk.CTkFrame(lend_main_frame, fg_color= '#363636', corner_radius= 12)
    sub_frame.pack(padx = 20, pady = 20, fill = 'both')

    sub_frame.grid_columnconfigure(0, weight=0)
    sub_frame.grid_columnconfigure(1, weight=1)


    # Line 1 
    user_label = ctk.CTkLabel(sub_frame, text = "User ID", fg_color= 'transparent')
    user_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    user_label.grid(row = 0, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    user_entry.grid(row = 0, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    # Line 2
    date_label = ctk.CTkLabel(sub_frame, text = "Date", fg_color= 'transparent')
    date_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    date_label.grid(row = 1, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    date_entry.grid(row = 1, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    # Line 3
    book_name_label = ctk.CTkLabel(sub_frame, text = "Book name", fg_color= 'transparent')
    book_name_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    book_name_label.grid(row = 2, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    book_name_entry.grid(row = 2, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    # Line 4
    book_id_label = ctk.CTkLabel(sub_frame, text = "Book ID", fg_color= 'transparent')
    book_id_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    book_id_label.grid(row = 3, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    book_id_entry.grid(row = 3, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    # Line 5
    name_label = ctk.CTkLabel(sub_frame, text = "Full name", fg_color= 'transparent')
    name_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    name_label.grid(row = 4, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    name_entry.grid(row = 4, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    # Line 6
    contact_label = ctk.CTkLabel(sub_frame, text = "Contact", fg_color= 'transparent')
    contact_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    contact_label.grid(row = 5, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    contact_entry.grid(row = 5, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    # Line 7
    address_label = ctk.CTkLabel(sub_frame, text = "Address", fg_color= 'transparent')
    address_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    address_label.grid(row = 6, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    address_entry.grid(row = 6, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')
    
    # child button | submit

    def submit():
        user_id = user_entry.get().strip()
        current_date = date_entry.get().strip()
        book_name = book_name_entry.get().strip()
        username = name_entry.get().strip()
        contact = contact_entry.get().strip()
        try:
            contact = int(contact)
            if len(str(contact)) > 10:
                msg.showerror("Client | Phone", "Invalid number length. Please enter a valid number!")
                return
        except ValueError:
            msg.showerror("Client | Phone", "Invalid phone number, example: 0123456789")
            return
        
        address = address_entry.get().strip()

        condition = False

        try:
            if not user_id and not current_date and not book_name and not username and not contact and not address:
                msg.showinfo("Client | Error 404!", "Unable to detect details, kindly fill it!")
                return
            else:
                condition = True
            
            if condition:
                try:
                    with open("book_issued.csv", 'a') as file:
                        file.write(f"\n{book_name},{current_date},{username},{user_id},{contact},{address}")
                        msg.showinfo("Client | Success", "Data updated Successfully!")
                        try:
                            document = pd.read_csv("book_issued.csv")
                            df = pd.DataFrame(document)

                            # Book counts | Book Name for Visuals
                            BookName = df["book_name"].to_list()
                            BookCounts = df.groupby("book_name").size().to_list()
                        except Exception:
                            msg.showerror("Client | Book name", "Unable to find such book in library.")
                            return
           
                except Exception:
                    msg.showerror("client | file error", "Unable to allocate data!")
                    return
        except Exception:
            msg.showerror("Admin", "Something went wrong while handling data")
            return


    submit_btn = ctk.CTkButton(lend_main_frame, text = "Proceed", fg_color= "#06BD00", hover_color= "grey",
                            command= submit)
    submit_btn.pack()



def return_book():
    DashPanel()

    return_main_frame = ctk.CTkFrame(dashboard, fg_color= "#282828")
    return_main_frame.pack(fill = 'both', expand = True)

    head_label = ctk.CTkLabel(return_main_frame, text = "Dashboard | Return Book", fg_color= 'black', corner_radius= 15)
    head_label.pack(fill = 'x', padx = 12, pady = 10)

    sub_frame = ctk.CTkFrame(return_main_frame, fg_color= '#363636', corner_radius= 12)
    sub_frame.pack(padx = 20, pady = 20, fill = 'both')

    sub_frame.grid_columnconfigure(0, weight= 0)
    sub_frame.grid_columnconfigure(1, weight= 1)

    # widgets
    date_label = ctk.CTkLabel(sub_frame, text = "Date", fg_color= 'transparent')
    date_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    date_label.grid(row = 0, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    date_entry.grid(row = 0, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    username_label = ctk.CTkLabel(sub_frame, text = "Username", fg_color= 'transparent')
    username_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    username_label.grid(row = 1, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    username_entry.grid(row = 1, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    book_id_label = ctk.CTkLabel(sub_frame, text = "Book ID", fg_color= 'transparent')
    book_id_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    book_id_label.grid(row = 2, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    book_id_entry.grid(row = 2, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    book_name_label = ctk.CTkLabel(sub_frame, text = "Book name", fg_color= 'transparent')
    book_name_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    book_name_label.grid(row = 3, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    book_name_entry.grid(row = 3, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    fine_label = ctk.CTkLabel(sub_frame, text = "Charges(fine)", fg_color= 'transparent')
    fine_entry = ctk.CTkEntry(sub_frame, border_width= 1)
    fine_label.grid(row = 4, column = 0, padx = (10,0), pady = 20, sticky= 'w')
    fine_entry.grid(row = 4, column = 1, padx = (60, 10), pady = 20, sticky= 'ew')

    submit_btn = ctk.CTkButton(return_main_frame, text = "Proceed", fg_color= "#06BD00", hover_color= "grey")
    submit_btn.pack()

#   Plotting class | Terminal

class plott:
    def __init__(self):
        pass


    def plotting():
        DashPanel()

        plot_main_frame  = ctk.CTkFrame(dashboard, fg_color= "#282828")
        plot_main_frame .pack(fill = 'both', expand = True)

        head_label = ctk.CTkLabel(plot_main_frame , text = "Dashboard | Analysis", fg_color= 'black', corner_radius= 15)
        head_label.pack(fill = 'x', padx = 12, pady = 10)

        sub_frame = ctk.CTkFrame(plot_main_frame , fg_color= '#363636', corner_radius= 12)
        sub_frame.pack(padx = 20, pady = 20, fill = 'both')


        def plot():
            book_data = pd.read_csv("Book_management.csv")

            fig, axis = plt.subplots(figsize=(5, 4), dpi=100)

            #   Sample data | plot
            data_x = book_data.book_name
            data_y = book_data.times_issued

            sns.barplot(x= data_x, y= data_y, ax= axis)
            sns.lineplot(x= data_x, y= data_y, ax= axis)

            axis.set_title("Issue of books")

            canvas = FigureCanvasTkAgg(fig, master= sub_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        
        #   Initiating 
        plot()


    #   Terminal

    def terminal_state():
        try:
            terminal_block.insert("end", ">>> ")
            terminal_block.focus()
        except Exception as e:
            msg.showinfo("Client | terminal","Unable to activate terminal")
            return
        bar_btn = ctk.CTkButton()


    def handle_enter(event, self):
        self.terminal_state()
        user_input = terminal_block.get("insert linestart", "insert").replace(">>> ", "").strip()

        terminal_block.insert("end", "\n>>> ")

        terminal_block.see("end")
        return "break"
    

    def bar_plot():
        book_data = pd.read_csv("Book_data.csv")
        sns.barplot(book_data)
        plt.show()


# Dashboard management | Main window for each functions

def DashPanel():
    if dashboard.winfo_exists():
        try:
            # msg.showinfo("Exists")
            for widget in dashboard.winfo_children():
                widget.destroy()
        except Exception:
            msg.showerror("Client - dashboard", "Unable to clear dashboard")


# Main Window
def main(ctk):

    # Global items
    global root, main_frame, dashboard

    ctk.set_appearance_mode("dark")
    root = ctk.CTk()
    root.title("Library")
    root.geometry("800x600")
    main_frame = ctk.CTkFrame(root, fg_color = "#373737")
    main_frame.pack(expand = True, fill = 'both')

    # tools | Methods | Bars | Frames
    key_panel()

    dashboard = ctk.CTkFrame(main_frame, fg_color = '#282828')
    dashboard.pack(side = 'left', fill = 'both', expand = True)


    root.mainloop()
    


main(ctk)
