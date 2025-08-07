from tkinter import * 
import psycopg
import bcrypt

# Window
root = Tk()
root.geometry('500x400+200+100')
root.resizable(False, False)
root.title('Registration & login')

# Frames section
general_heading_frame = Frame(root)
general_heading_frame.pack()

registration_heading_frame = Frame(root)
registration_heading_frame.pack()

registration_frame = Frame(root)
registration_frame.pack()

login_heading_frame = Frame(root)
login_heading_frame.pack()

login_frame = Frame(root)
login_frame.pack()

result_frame = Frame(root)
result_frame.pack()



root.mainloop()