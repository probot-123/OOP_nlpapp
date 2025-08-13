from tkinter import *
from my_db import Database
from my_api import API
from tkinter import messagebox

class NLPApp:

    def __init__(self):
        self.apio=API()
        self.dbo=Database()
        self.root=Tk()
        self.root.title("NLPapp")
        self.root.iconbitmap("resources/favicon.ico")
        self.root.geometry("360x600")
        self.root.configure(bg="#A3E44C")
        self.login_gui()
        self.root.mainloop()

    def login_gui(self):
        self.clear()
        heading=Label(self.root,text="NLP APP",bg="#A3E44C",fg="black")
        heading.pack(pady=(30,10))
        heading.configure(font=("verdana",24,"bold"))
        
        label1=Label(self.root,text="Enter email:")
        label1.pack(pady=(10,10))
        
        self.email_input=Entry(self.root,width=50)
        self.email_input.pack(pady=(5,10),ipady=4)
          
        label2=Label(self.root,text="Enter password:")
        label2.pack(pady=(10,10))
        
        self.password_input=Entry(self.root,width=50,show="*")
        self.password_input.pack(pady=(5,10),ipady=4)

        login_button=Button(self.root,text="Login",width=30,height=2,command=self.perform_login)
        login_button.pack(pady=(10,10))
        
        label2=Label(self.root,text="Not a member?")
        label2.pack(pady=(10,10))

        redirect_button=Button(self.root,text="Register Now",command=self.register_gui)
        redirect_button.pack(pady=(10,10))
    
    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()

    def register_gui(self):
        self.clear() 
        heading=Label(self.root,text="NLP APP",bg="#A3E44C",fg="black")
        heading.pack(pady=(30,10))
        heading.configure(font=("verdana",24,"bold"))

        label0=Label(self.root,text="Enter name:")
        label0.pack(pady=(10,10))
        
        self.name_input=Entry(self.root,width=50)
        self.name_input.pack(pady=(5,10),ipady=4)
        
        label1=Label(self.root,text="Enter email:")
        label1.pack(pady=(10,10))
        
        self.email_input=Entry(self.root,width=50)
        self.email_input.pack(pady=(5,10),ipady=4)
          
        label2=Label(self.root,text="Enter password:")
        label2.pack(pady=(10,10))
        
        self.password_input=Entry(self.root,width=50,show="*")
        self.password_input.pack(pady=(5,10),ipady=4)

        register_button=Button(self.root,text="Register",width=30,height=2,command=self.perform_registration)
        register_button.pack(pady=(10,10))
        
        label2=Label(self.root,text="Alraedy a member?")
        label2.pack(pady=(10,10))

        redirect_button=Button(self.root,text="Login Now",command=self.login_gui)
        redirect_button.pack(pady=(10,10))  

    def perform_registration(self):
        name=self.name_input.get()
        email=self.email_input.get()
        password=self.password_input.get()
        response=self.dbo.add_data(name,email,password)
        if response:
           messagebox.showinfo("Suceess","registration successful.You can login.")
        else:
           messagebox.showerror("Error","email exists")

    def perform_login(self):
        email=self.email_input.get()
        password=self.password_input.get()
        response=self.dbo.search(email,password)
        if response:
           messagebox.showinfo("Suceess","Login Successful")
           self.home_gui()
        else:
           messagebox.showerror("Error","email/password incorrect") 


    def home_gui(self):
        self.clear()
        heading=Label(self.root,text="NLP APP",bg="#A3E44C",fg="black")
        heading.pack(pady=(30,10))
        heading.configure(font=("verdana",24,"bold"))
        sentiment_button=Button(self.root,text="Sentiment Analysis",width=30,height=4,command=self.sentiment_gui)
        sentiment_button.pack(pady=(10,10))
        ner_button=Button(self.root,text="Named Entity Recognization",width=30,height=4)
        ner_button.pack(pady=(10,10))
        emotion_button=Button(self.root,text="Emotion prediction",width=30,height=4)
        emotion_button.pack(pady=(10,10))
        logout_button=Button(self.root,text="Logout Now",command=self.login_gui)
        logout_button.pack(pady=(10,10))                
    
    def sentiment_gui(self):
        self.clear()
        heading1=Label(self.root,text="NLP APP",bg="#A3E44C",fg="black")
        heading1.pack(pady=(30,10))
        heading1.configure(font=("verdana",24,"bold"))
        heading2=Label(self.root,text="Sentiment Analysis",bg="#A3E44C",fg="red")
        heading2.pack(pady=(10,20))
        heading2.configure(font=("verdana",15))
        sentiment_label=Label(self.root,text="Enter the text")
        sentiment_label.pack(pady=(10,10))
        self.text_input=Entry(self.root,width=50)
        self.text_input.pack(pady=(5,10),ipady=4)
        analyze_button=Button(self.root,text="Analyze Sentiment",width=30,height=4,command=self.do_sentiment_analysis)
        analyze_button.pack(pady=(10,10))
        self.result_label=Label(self.root,text="",bg="#A3E44C",fg="black")
        self.result_label.pack(pady=(10,10))
        self.result_label.configure(font=("verdana",16))
        goback_button=Button(self.root,text="Goback",command=self.home_gui)
        goback_button.pack(pady=(10,10))                
    
    def do_sentiment_analysis(self):
      text=self.text_input.get()
      response=self.apio.sentiment_analysis(text)
      txt=""
      for i in response["scored_labels"]:
        txt+=((i["label"]).lower())
        txt+='\n'
      self.result_label['text']=txt

nlp=NLPApp()