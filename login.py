from tkinter import *
from tkinter import messagebox
from PIL import ImageTk
import mysql.connector
import os
#database connection

con = mysql.connector.connect(host="localhost",port= "3306",user="root",password="", database= "login")
#if(con):
    #print("Database Connection successful")      

#Functionality Part

def on_enter(x):
    if userName.get() == '':
        userName.delete(0,END)
   
def on_enter1(x):
    if userPass.get() == 'Password':
        userPass.delete(0,END)
def alert():
    messagebox.showwarning("Alert", "All Fill are required")

def validation():
    if userName.get() == '':
       alert()
    elif userPass.get() == '':
        alert()    
    else:
        messagebox.showinfo("Alert", "Login unSuccessful")

def msg():
    messagebox.showinfo("Alert", "Login Successful")
  
    

def main_page():
    if userName.get() == '' or userPass.get() == '' or userName.get() == 'Username' or userPass.get() == 'Password':
        alert()
    else:
        my_cursor = con.cursor()
        sql = "select * from user where Username = '%s' AND Password = '%s'" % (userName.get(), userPass.get())
        my_cursor.execute(sql)
        selectD = my_cursor.fetchone()
        if (selectD):
            root.destroy()
            import PredictionInterface  # Open the PredictionInterface.py file
        else:
            messagebox.showinfo("Alert", "Incorrect Login Details")

def reset_password_window():
    # Create a new window for password reset
    reset_window =Toplevel(root)
    reset_window.title('Password Reset')
    reset_window.geometry('400x200')
    reset_window.resizable(False, False)

# Background Image for Password Reset Form
    bgimg_reset = ImageTk.PhotoImage(file='C:/Users/USER/Desktop/Age Prediction/image/1.jpg')  # Replace with your image file
    bgLabel_reset = Label(reset_window, image=bgimg_reset)
    bgLabel_reset.place()
    bgLabel_reset.pack()
    bgLabel_reset.place(y=0, x=0)
    

    reset_heading = Label(reset_window, text="Reset Password", font=('consalas', 14, 'bold'))
    reset_heading.pack(pady=10)

    # Entry widgets for the new password
    new_password_label = Label(reset_window, text="New Password", font=('arial', 11, 'bold'))
    new_password_label.pack()
    new_password_entry = Entry(reset_window, show='*', width=25, font=('arial', 11), bd=2)
    new_password_entry.pack()

    confirm_password_label = Label(reset_window, text="Confirm Password", font=('arial', 11, 'bold'))
    confirm_password_label.pack()
    confirm_password_entry = Entry(reset_window, show='*', width=25, font=('arial', 11), bd=2)
    confirm_password_entry.pack()

    def update_password():
        new_password = new_password_entry.get()
        confirm_password = confirm_password_entry.get()
        
        if new_password == "" or confirm_password == "":
           messagebox.showerror("Password Reset", "All fields are required.")

        elif new_password == confirm_password:
            # Update the password in the database
            my_cursor = con.cursor()
            sql = "UPDATE user SET Password = %s WHERE Username = %s"
            data = (new_password, userName.get())
            my_cursor.execute(sql, data)
            con.commit()

            messagebox.showinfo("Password Reset", "Password has been reset successfully.")
            reset_window.destroy()
        else:
            messagebox.showwarning("Password Reset", "Passwords do not match. Please try again.")

    save_button = Button(reset_window, text="Save", bg='#030F0D', width=15, height=2, fg='white',
                        font=('consalas', 9, 'bold'), cursor='hand2', command=update_password)
    save_button.pack(pady=10)

    # Hide the main login window
    root.withdraw()

   

#GUI Part
root = Tk()
root.title('Age Prediction System')
root.geometry('600x500+400+100')
#root.configure(bg = "#fff")
root.resizable(False,False)
bgimg = ImageTk.PhotoImage(file='C:/Users/USER/Desktop/Age Prediction/image/Camou.jpg')

bgLabel  = Label(root, image=bgimg)
bgLabel.place()
bgLabel.pack()
icon = ImageTk.PhotoImage(file='C:/Users/USER/Desktop/Age Prediction/image/Skull.jpg')
root.iconphoto(False,icon)
heading = Label(root, text="ADMIN LOGIN", font=('cursive',24,'italic'),bg='#2C2B0F',fg='white')
heading.place(x=200, y=60)

username_label = Label(root, text="Username", font=('akira', 11, 'bold'), fg='white', bg='#2C2B0F')
username_label.place(x=200, y=125)
userName = Entry(root,width=25,font= ('arial',11),bd=2,bg='white', fg='#011307')
userName.place(x=200,y=150)
userName.insert(0,'')
userName.bind('<FocusIn>', on_enter)
frame1 = Frame(root, width=200,height=2,bg='white')
frame1.place(x=200,y=170)


password_label = Label(root, text="Password", font=('akira', 11, 'bold'), fg='white', bg='#2C2B0F')
password_label.place(x=200, y=190)
userPass = Entry(root, show="*",width=25,font= ('arial',11),bd=2,bg='white',fg='#011307')
userPass.place(x=200,y=215)
userPass.insert(0,'')
userPass.bind('<FocusIn>', on_enter1 )
frame2 = Frame(root, width=200,height=2,bg='white')
frame2.place(x=200,y=220)

submitBtn = Button(root,text = 'Login',bg = '#2C2B0F', width =28, height=3,fg='white', 
font=('consalas',9,'bold'),cursor='hand2',command=main_page, activebackground='#2C2B0F',
activeforeground="white",bd="4")
submitBtn.place(x=201,y=280)

fgPass = Label(root, text="Forgot Password", font=('consalas', 9, 'bold'), cursor='hand2', bg='#2C2B0F', fg='white')
fgPass.place(x=297, y=250)  # Adjusted y-coordinate
fgPass.bind("<Button-1>", lambda event=None: reset_password_window())

########--------------------------------------------------------------------------------------------------#####




root.mainloop()