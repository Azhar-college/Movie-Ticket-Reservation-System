import tkinter as tk
from tkinter import ttk

from tkinter import messagebox
import mysql.connector as myconn


class movies():
    def __init__(self,root):
        self.root = root
        self.root.title("Movie Ticket Reservation ")

        self.width = self.root.winfo_screenwidth()   #global variables(width)
        self.height= self.root.winfo_screenheight()  #global variables(height)
        self.root.geometry(f"{self.width}x{self.height}+0+0")
         #0+0-> it means pad from 1st row and 1st column.

        #Here we create title of movie by using Label attributes and pack attributes. 
        movie_title=tk.Label(self.root, text="Movie Ticket Reservation"
                             ,bd=4 ,relief="raised", bg="brown"
                             ,fg="white",font=("Arial",50,"bold") )
        
        movie_title.pack(side="top", fill="x")

        #global variable:
        self.row = 4
        self.seat = 5

        #Frame.
        self.frame= tk.Frame(self.root , bd=5, relief="ridge", bg=self.colour(150,160,130))
        self.frame.place(width=self.width-200, height=self.height-150, x=100 , y=100) 

        opt_lbt=tk.Label(self.frame, text="Select_Option", bg=self.colour(150,160,130)
                         ,font=("Arial", 15,"bold"))
        
        opt_lbt.grid(row=0, column=0, padx=20, pady=30)

        # Take option from database with same spalling :
        self.option = ttk.Combobox(self.frame, width=17, values=("First","Second","Third")
                                   ,font=("Arial", 15,"bold"))
        
        #For choose option :
        self.option.set("Select")
        self.option.grid(row=0,column=1, padx=10,pady=30)
                                
        name_lbl=tk.Label(self.frame, text="Your Name:", bg=self.colour(150,160,130)
                         ,font=("Arial", 15,"bold"))
        name_lbl.grid(row=0, column=2, padx=20, pady=30)
        
        #For input name:
        self.name =tk.Entry(self.frame, width=18, bd=2 , font=("Arial",15,"bold"))
        self.name.grid(row=0, column=3, padx=10,pady=30)

        #Buttons: For resereved seat>
        res_button= tk.Button(self.frame, text="Reserved",command= self.reservefun ,width=8
                              , font=("Arial",15,"bold"), bd=3, relief="raised")
        res_button.grid(row=0, column=4, padx=30, pady=30)
        self.tabfun()

    #Nested frame:
    def tabfun(self):
        tab_frame= tk.Frame(self.frame, bd=5, relief="sunken", bg="cyan")
        tab_frame.place(width=self.width-300, height=self.height-310, x=50, y=90)

        #Scroolbar in bottom:
        x_scrol = tk.Scrollbar(tab_frame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")
        
        #Scroolbar in Right:
        y_scrol = tk.Scrollbar(tab_frame, orient="vertical")
        y_scrol.pack(side="right" , fill="y")


        self.table = ttk.Treeview(tab_frame, xscrollcommand=x_scrol.set ,yscrollcommand=y_scrol.set
                                  ,columns=("show_no","show_time","movie_name","price","Seats"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)
        
        self.table.heading("show_no"    ,text="Show_No")
        self.table.heading("show_time"  ,text="Movie_time")
        self.table.heading("movie_name" ,text="Movie_Name")
        self.table.heading("price"      ,text="Ticket_price")
        self.table.heading("Seats"      ,text="Available_seats")
        self.table["show"] = "headings"        

        self.table.column("show_no"    ,width=150)
        self.table.column("show_time"  ,width=200)
        self.table.column("movie_name" ,width=200)
        self.table.column("price"      ,width=100)
        self.table.column("Seats"      ,width=100)
        
        self.table.pack(fill="both", expand=1)

        self.showfun()

    def showfun(self):
        try:
            self.db_fun()
            self.cursor.execute("select * from movies")
            
            rows = self.cursor.fetchall()
            self.table.delete(*self.table.get_children())

            for i in rows:
                self.table.insert('',tk.END,values=i)

            self.con.close()    


        except Exception as e:
            tk.messagebox.showerror("Error", f"Error: {e}")
            
    def reservefun(self):
        opt = self.option.get()
        name = self.name.get()

        if opt and name:
            try:
                self.db_fun()
                self.cursor.execute("select movie_name, price, Seats from movies where show_no = %s", (opt,))
                row = self.cursor.fetchone()

                if row[2] > 0:
                    if self.row > 0:
                        if self.seat > 0:
                            self.seat=self.seat-1
                            upd_seat=row[2]-1

                            self.cursor.execute("update movies set seats=%s where show_no=%s ",(upd_seat,opt))
                            self.con.commit()

                            tk.messagebox.showinfo("Sucess", f"Seat No.{5-self.seat} is reserved in Row.{5-self.row}  For Mr/Mrs.{name}\nNow pay Amount{row[1]}" )

                            self.cursor.execute("select * from movies ")
                            data=self.cursor.fetchall()
                            self.table.delete(* self.table.get_children()) 

                            for i in data :
                                self.table.insert('',tk.END, values=i)
                            self.con.close()                         
                                                   

                        else:
                            self.row = self.row-1
                            self.seat = 5    


                else:
                    tk.messagebox.showerror("Error" , f"Sorry Mr/Mrs.{name} All Seats are resered")    


            except Exception as e:
                tk.messagebox.showerror("Error", f"Error: {e}")
    

        else:
            tk.messagebox.showerror("Error" , "Please Select Option and Enter Name ")   
        
        
    def db_fun(self):
        self.con = myconn.connect(host="localhost",user="root",password="Az12rqu3"
                                  ,database="movie_ticket_reservation")    
        self.cursor = self.con.cursor(buffered=True)   

    def colour(self, r,g,b):
        return f"#{r:02x}{g:02x}{b:02x}"


root = tk.Tk()
obj=movies(root)

root.mainloop()