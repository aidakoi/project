import sqlite3
import tkinter
import re



cnt = sqlite3.connect("shop.db")
userId = ''

def login(txtUser, txtPass, lblMsg, btnLogin, btnShopPanel, btncart):
    global userId
    user = txtUser.get()
    pas = txtPass.get()
    if user == '' or pas == '':
        lblMsg.configure(text="Please Fill the Inputs", fg="red")
        return
    query = f'''
            SELECT * FROM users WHERE username="{user}" AND password="{pas}"
           '''
    result = cnt.execute(query)
    data = result.fetchall()
    if len(data) < 1:
        lblMsg.configure(text="Wrong Username or Password...", fg="red")
        return
    lblMsg.configure(text="Welcome to Your Account!", fg="green")
    query = f'''
            SELECT id FROM users WHERE username="{user}"
          '''
    result = cnt.execute(query)
    data = result.fetchall()
    userId = data[0][0]
    txtUser.delete(0, "end")
    txtPass.delete(0, "end")
    btnLogin.configure(state="disabled")
    btnShopPanel.configure(state="active")
    btncart.configure(state="active")

def validate(user, pas, cpas, addr):
    if user == '' or pas == '' or cpas == '' or addr == '':
        return False, "Error:Please Fill the Inputs"
    elif pas != cpas:
        return False, 'ERROR: Password and Confirm Mismatch!'
    query = f'''
            Select * From users WHERE username="{user}"
          '''
    result = cnt.execute(query)
    data = result.fetchall()
    if len(data) > 0:
        return False, "ERROR:Username Already Exist"

    regular = r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$"
    if not re.match(regular, pas):
        return False, "Invalid Password!!"

    return True, ''

def signup():
    def register():
        user = txtUser.get()
        pas = txtPass.get()
        cpas = txtcPass.get()
        addr = txtAddr.get()
        result, msg = validate(user, pas, cpas, addr)
        if not result:
            lblMsg.configure(text=msg, fg='red')
            return
        query = f'''
                INSERT INTO users (username,password,address,score)
                VALUES("{user}","{pas}","{addr}",0)
              '''
        cnt.execute(query)
        cnt.commit()
        lblMsg.configure(text='Your data registered successfully!', fg="green")
        txtUser.delete(0, "end")
        txtPass.delete(0, "end")
        txtcPass.delete(0, "end")
        txtAddr.delete(0, "end")
    winSignup = tkinter.Toplevel()
    winSignup.title("Signup Panel")
    winSignup.geometry('300x300')

    lblUser = tkinter.Label(winSignup, text="Username:")
    lblUser.pack()
    txtUser = tkinter.Entry(winSignup, width=30)
    txtUser.pack()

    lblPass = tkinter.Label(winSignup, text="Password:")
    lblPass.pack()
    txtPass = tkinter.Entry(winSignup, width=30)
    txtPass.pack()

    lblcPass = tkinter.Label(winSignup, text="Password Confirm:")
    lblcPass.pack()
    txtcPass = tkinter.Entry(winSignup, width=30)
    txtcPass.pack()

    lblAddr = tkinter.Label(winSignup, text="Address:")
    lblAddr.pack()
    txtAddr = tkinter.Entry(winSignup, width=30)
    txtAddr.pack()

    lblMsg = tkinter.Label(winSignup, text='')
    lblMsg.pack()

    btnRegister = tkinter.Button(winSignup, text="Register", command=register)
    btnRegister.pack()

    winSignup.mainloop()

def shopPanel():
    def add2cart():
        pid = txtId.get()
        pnum = txtNum.get()
        if pid == '' or pnum == '':
            lblMsg3.configure(text='please fill the inputs!', fg="red")
            return
        if (not pid.isdigit()) or (not pnum.isdigit()):
            lblMsg3.configure(text='invalid data!', fg="red")
            return
        query = f'''
                SELECT * FROM products WHERE id={int(pid)}  
              '''
        result = cnt.execute(query)
        data = result.fetchall()
        if len(data) < 1:
            lblMsg3.configure(text='invalid id!', fg='red')
            return

        query = f'''
               SELECT * FROM products WHERE id={int(pid)} AND numbers>={int(pnum)}    
             '''
        result = cnt.execute(query)
        data = result.fetchall()
        if len(data) < 1:
            lblMsg3.configure(text='Not Enough Products!', fg='red')
            return
        query = f'''
                INSERT INTO cart (uid,pid,numbers)
                VALUES({userId},{int(pid)},{int(pnum)})
               '''
        cnt.execute(query)
        cnt.commit()

        query = f'''
                    UPDATE products SET numbers=numbers-{int(pnum)} WHERE id={int(pid)}
               '''
        cnt.execute(query)
        cnt.commit()

        lblMsg3.configure(text='Saved to Cart!', fg='green')
        lstbox.delete(0, 'end')
        products = getProducts()
        for item in products:
            text = f'Id:{item[0]} ** Name:{item[1]} ** Price:{item[2]} ** Numbers:{item[3]} '
            lstbox.insert("end", text)

        txtId.delete(0, 'end')
        txtNum.delete(0, 'end')

    winShop = tkinter.Toplevel()
    winShop.title("Shop Panel...")
    winShop.geometry('400x300')
    lstbox = tkinter.Listbox(winShop, width=60)
    lstbox.pack()
    products = getProducts()
    for item in products:
        text = f'Id:{item[0]} ** Name:{item[1]} ** Price:{item[2]} ** Numbers:{item[3]} '
        lstbox.insert("end", text)

    lblId = tkinter.Label(winShop, text='Product id: ')
    lblId.pack()
    txtId = tkinter.Entry(winShop)
    txtId.pack()

    lblNum = tkinter.Label(winShop, text='Product Numbers: ')
    lblNum.pack()
    txtNum = tkinter.Entry(winShop)
    txtNum.pack()

    lblMsg3 = tkinter.Label(winShop, text='')
    lblMsg3.pack()

    btnShop = tkinter.Button(winShop, text='Add to Cart', command=add2cart)
    btnShop.pack()

    winShop.mainloop()

def getProducts():
    query = '''
            SELECT * FROM products
        '''
    result = cnt.execute(query)
    data = result.fetchall()
    return data







def show_cart():
    if not userId:
        return

    win_cart = tkinter.Toplevel()
    win_cart.title("Your Cart")
    win_cart.geometry("350x300")

    query = f'''
        SELECT pid, numbers FROM cart WHERE uid={userId}
    '''
    result = cnt.execute(query)
    data = result.fetchall()

    lblmsg10 = tkinter.Label(win_cart, text='')
    lblmsg10.pack()

    if not data:
        lblmsg10.configure(text="Your cart is empty.")
    else:
        for pid, count in data:
            query = f'''
                SELECT pname, price FROM products WHERE id={pid}
            '''
            result = cnt.execute(query)
            product_data = result.fetchall()
            if len(product_data) > 0 and len(product_data[0]) > 1:
                pname = product_data[0][0]
                price = product_data[0][1]
                tprice= price*count
                text = f"name: {pname} , Count: {count}  , Total: {tprice}"
                tkinter.Label(win_cart, text=text).pack()





    def submit():
        if not userId:
            return

        query = f'''
        SELECT pid, numbers FROM cart WHERE uid={userId}
                  '''
        result = cnt.execute(query)
        data = result.fetchall()
        if not data:
            lblmsg10.configure(text="Your cart is empty.")
            return

        for pid, numbers in data:
            query = f'''
                INSERT INTO orders (uid, pid, numbers, order_date)
                VALUES ({userId}, {pid}, {numbers}, CURRENT_TIMESTAMP)
            '''
            cnt.execute(query)

        query = f'''DELETE FROM cart WHERE uid={userId}'''
        cnt.execute(query)
        cnt.commit()

        lblmsg10.configure(text="orders saved!",fg='green')

    def cancel():
        if not userId:
            return

        query = f'''
        SELECT pid, numbers FROM orders WHERE uid={userId}
                   '''
        result = cnt.execute(query)
        data = result.fetchall()

        if not data:
            lblmsg10.configure(text="No orders to cancel.",fg='red')
            return

        for pid, numbers in data:
            query = f'''
                UPDATE products SET numbers = numbers + {numbers} WHERE id={pid}
            '''
            cnt.execute(query)

        query = f'''
        DELETE FROM orders WHERE uid={userId}
               '''
        cnt.execute(query)
        cnt.commit()

        lblmsg10.configure(text="orders canceled!",fg='green')

    win_cartbtn = tkinter.Button(win_cart, text="Submit", command=submit)
    win_cartbtn.pack()

    win_cartbtn1 = tkinter.Button(win_cart, text="Cancel", command=cancel)
    win_cartbtn1.pack()

    win_cart.mainloop()





