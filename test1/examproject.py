import tkinter
import sqlite3
import json
from examfusers import *


#تمرین اختصاصی من نیاز به تشکیل جدول جدید تو دیتابیس داشت بخاطر همین فایل dev رو هم براتون آپلود کردم


win=tkinter.Tk()
win.title("Login Panel")
win.geometry("250x250")

lblUser=tkinter.Label(win,text="Username:")
lblUser.pack()
txtUser=tkinter.Entry(win,width=30)
txtUser.pack()

lblPass=tkinter.Label(win,text="Password:")
lblPass.pack()
txtPass=tkinter.Entry(win,width=30)
txtPass.pack()

lblMsg=tkinter.Label(win,text='')
lblMsg.pack()

btnLogin=tkinter.Button(win,text="Login",width=15,command=lambda :login(txtUser,txtPass,lblMsg,btnLogin,btnShopPanel,btncart))
btnLogin.pack()

btnSignup=tkinter.Button(win,text="Signup",width=15,command=signup)
btnSignup.pack()

btnShopPanel=tkinter.Button(win,text="Shop Panel",width=15,command=shopPanel,state='disabled')
btnShopPanel.pack()



btncart=tkinter.Button(win,text="Shop Cart",width=15,command=show_cart,state='disabled')
btncart.pack()


win.mainloop()