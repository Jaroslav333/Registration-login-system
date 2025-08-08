from tkinter import * 
import psycopg
import bcrypt

# Window
root = Tk()
root.geometry('500x400+200+100')
root.resizable(False, False)
root.title('Registration & login')

## Functions
# function to create table
def create():
    try:
        query = '''CREATE TABLE IF NOT EXISTS bank_user (
                    id SERIAL PRIMARY KEY,
                    bank_user_name VARCHAR (250),
                    email VARCHAR (250),
                    password VARCHAR (250)
                )'''
        with psycopg.connect(dbname='bankdb', user='myuser', password='admin', host='localhost', port='5432') as connection:
            with connection.cursor() as cur:
                cur.execute(query)
    except psycopg.DatabaseError as e:
        print(f'Database Error: {e}')
    except Exception as e:
        print(f'Error: {e}')
create()

# function to creation hash from password
def pasword_to_hash(password):
    try:
        password_bytes = bytes(password, encoding='utf-8')
        hash = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        return hash
    except Exception as e:
        print(f'Error during hashing password process: {e}')
        return None

# function to insert data into database 
def insert_bank_user(name, email, password):
    try:
        name = name_entry.get()
        email = email_entry.get()
        password = password_entry.get()

        name_entry.delete(0, END)
        email_entry.delete(0, END)
        password_entry.delete(0, END)

        if name == '' or email == '' or password == '':
            result_label['text'] = 'Set correct values !'
        elif '@' not in email or '.' not in email:
            result_label['text'] = 'Set correct email address !'
        else:
            query = '''INSERT INTO bank_user (bank_user_name, email,       password)
                    VALUES (%s, %s, %s)'''
            with psycopg.connect(dbname='bankdb', user='myuser', password='admin', host='localhost', port='5432') as connection:
                with connection.cursor() as cur:
                    hash = pasword_to_hash(password)
                    cur.execute(query, (name, email, hash))
    except psycopg.DatabaseError as e:
        print(f'Database Error: {e}')
    except Exception as e:
        print(f'Error: {e}')

# fuction to get has from database 
def get_hash_from_database(email):
    try:
        query = '''SELECT password FROM bank_user WHERE email = %s'''
        with psycopg.connect(dbname='bankdb', user='myuser', password='admin', host='localhost', port='5432') as connection:
            with connection.cursor() as cur:
                cur.execute(query, (email,))
                user_hash = cur.fetchone()
                if user_hash:
                    return bytes.fromhex(user_hash[0][2:])
                else:
                    return b''
    except psycopg.DatabaseError as e:
        print(f'Database Error: {e}')
        return b''
    except Exception as e:
        print(f'Error: {e}')
        return b''

# function to veriffication login
def login_authentication(email, password):
    try:
        hash = get_hash_from_database(email)
        password_bytes = bytes(password, encoding='utf-8')

        if hash == b'':
            result_label['text'] = 'No valid login'
        else:
            if bcrypt.checkpw(password_bytes, hash):
                result_label['text'] = 'Succesfull login !'
            else:
                result_label['text'] = 'No valid password !'
    except Exception as e:
        result_label['text'] = 'Error during authentication process !'
        print(f'Error: {e}')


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

# Heading
general_label = Label(general_heading_frame, text='Register & Login system', font=('Times New Roman', 17, 'bold'))
general_label.pack()

# Registration section
registration_heading_label = Label(registration_heading_frame, text='Registration', font=('Arial', 13, 'bold'))
registration_heading_label.pack()

name_label = Label(registration_frame, text='Name: ')
name_label.grid(row=0, column=0)

name_entry = Entry(registration_frame)
name_entry.grid(row=0, column=1)

email_label = Label(registration_frame, text='E-mail: ')
email_label.grid(row=1, column=0)

email_entry = Entry(registration_frame)
email_entry.grid(row=1, column=1)

password_label = Label(registration_frame, text='Password: ')
password_label.grid(row=2, column=0)

password_entry = Entry(registration_frame, show='*')
password_entry.grid(row=2, column=1)

button_register = Button(registration_frame, text='Registrate', command=lambda:insert_bank_user(name_entry.get(), email_entry.get(), password_entry.get()))
button_register.grid(row=3, column=1)

# Login section
login_heading_label = Label(login_heading_frame, text='Login', font=('Arial', 13, 'bold'))
login_heading_label.pack()

login_email_label = Label(login_frame, text='E-mail: ')
login_email_label.grid(row=0, column=0)

login_email_entry = Entry(login_frame)
login_email_entry.grid(row=0, column=1)

login_password_label = Label(login_frame, text='Password: ')
login_password_label.grid(row=1, column=0)

login_password_entry = Entry(login_frame, show='*')
login_password_entry.grid(row=1, column=1)

button_login = Button(login_frame, text='Login', command=lambda:login_authentication(login_email_entry.get(), login_password_entry.get()))
button_login.grid(row=2, column=1)

# Result section
result_label = Label(result_frame)
result_label.pack()



root.mainloop()