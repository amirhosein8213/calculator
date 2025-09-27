import sys
import os

def resource_path(relative_path):
    try:
        # برای exe
        base_path = sys._MEIPASS
    except Exception:
        # برای حالت عادی
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


from tkinter import*
import math
win=Tk()
win.geometry('800x750')

win.title('ماشین حساب')
win.config(background='black')

lb_text=Label(win,text='welcome!',font=('Tahoma',16),foreground='white',background='black')
lb_text.place(x=10,y=10)

en_value=Entry(win,font=('tamoha',40),background='white',foreground='black',)
en_value.place(x=10,y=50)

lb_result=Label(win,text='result:',font=('tamoha',25),background='orange',foreground='white')
lb_result.place(x=10,y=140)

lb_re=Label(win,text='0',font=('tamoha',25))
lb_re.place(x=110,y=140)

def mohasebe():
    if en_value.get():
        try:
            natije=eval(en_value.get())
            lb_re.config(text=natije)
            
        except ZeroDivisionError:
            lb_re.config(text='ZeroDivisionError',foreground='red')
            
        except NameError:
            lb_re.config(text='Error',foreground='red')
            
        else:
            lb_re.config(foreground='black')
            
            history.insert(END,(en_value.get(),'=',natije))
        
        

bt_hesab=Button(win,text='mohasebe',font=('tamoha',24),
                background='green',foreground='white',
                command= mohasebe
)
bt_hesab.place(x=600,y=50)





def add7():
    en_value.insert(END,'7')
    
    
image7 = PhotoImage(file=resource_path("7.png")) 
bt_7=Button(win,command=add7,image=image7)
bt_7.place(x=10,y=200)


def add8():
    en_value.insert(END,'8')
    
image8= PhotoImage(file=resource_path("8.png")) 
bt_8=Button(win,command=add8,image=image8)
bt_8.place(x=100,y=200)



def add9():
    en_value.insert(END,'9')
    
image9= PhotoImage(file=resource_path("9.png")) 
bt_9=Button(win,command=add9,image=image9)
bt_9.place(x=190,y=200)



def add4():
    en_value.insert(END,'4')
    
image4= PhotoImage(file=resource_path("4.png")) 
bt_4=Button(win,command=add4,image=image4)
bt_4.place(x=10,y=300)



def add5():
    en_value.insert(END,'5')
    
image5= PhotoImage(file=resource_path("5.png")) 
bt_5=Button(win,command=add5,image=image5)
bt_5.place(x=100,y=300)



def add6():
    en_value.insert(END,'6')
    
image6= PhotoImage(file=resource_path("6.png")) 
bt_6=Button(win,command=add6,image=image6)
bt_6.place(x=190,y=300)



def add1():
    en_value.insert(END,'1')
    
image1= PhotoImage(file=resource_path("1.png")) 
bt_1=Button(win,command=add1,image=image1)
bt_1.place(x=10,y=400)



def add2():
    en_value.insert(END,'2')
    
image2= PhotoImage(file=resource_path("2.png")) 
bt_2=Button(win,command=add2,image=image2)
bt_2.place(x=100,y=400)



def add3():
    en_value.insert(END,'3')
    
image3= PhotoImage(file=resource_path("3.png")) 
bt_3=Button(win,command=add3,image=image3)
bt_3.place(x=190,y=400)



def add0():
    en_value.insert(END,'0')
    
image0= PhotoImage(file=resource_path("0.png")) 
bt_0=Button(win,command=add0,image=image0)
bt_0.place(x=100,y=500)

imageexit=PhotoImage(file=resource_path('exit.png'))
bt_exists=Button(win,command=win.quit,image=imageexit)
bt_exists.place(x=680,y=650)



def momaiez():
    en_value.insert(END,'.')
imagemomaiez= PhotoImage(file=resource_path("m(3).png")) 
bt_momaiez=Button(win,command=momaiez,image=imagemomaiez,width=64,height=64)
bt_momaiez.place(x=190,y=500)


def back():
   en_value.delete(len(en_value.get())-1)
imageback= PhotoImage(file=resource_path("back.png")) 
bt_back=Button(win,command=back,image=imageback,width=60)
bt_back.place(x=360,y=200)



def valuedelete():
   en_value.delete(0,END)
imagevaluedelete= PhotoImage(file=resource_path("exit.png")) 
bt_valuedelete=Button(win,command=valuedelete,image=imagevaluedelete)
bt_valuedelete.place(x=10,y=500)

history=Listbox(win,width=55,height=30)
history.place(x=430,y=140)



def clear():
    history.delete(0,END)
    
imageclear= PhotoImage(file=resource_path("clear.png")) 
bt_clear=Button(win,command=clear,image=imageclear)
bt_clear.place(x=600,y=650)
    
    
    
def zarb():
    en_value.insert(END,'*')
     
bt_zarb=Button(win,command=zarb,text='*',background='black',foreground='white',font=('tamoha',27),width=2)
bt_zarb.place(x=300,y=300)



def division():
    en_value.insert(END,'/')
     
bt_divisio=Button(win,command=division,text='/',background='black',foreground='white',font=('tamoha',27),width=2)
bt_divisio.place(x=370,y=300)



def plus():
    en_value.insert(END,'+')
     
bt_divisio=Button(win,command=plus,text='+',background='black',foreground='white',font=('tamoha',27),width=2)
bt_divisio.place(x=300,y=400)


def tafrigh():
    en_value.insert(END,'-')
bt_tafrigh=Button(win,command=plus,text='-',background='black',foreground='white',font=('tamoha',27),width=2)
bt_tafrigh.place(x=370,y=400)

def log():
    if en_value.get():
        try:
            natije=math.log(int(en_value.get()))
            lb_re.config(text=natije)
            
        except:
            lb_re.config(text='error!')
            
        else:
            history.insert(END,('log:',en_value.get(),'=',natije))
 
bt_log=Button(win,command=log,text='log',background='black',foreground='white',font=('tamoha',27),width=2)
bt_log.place(x=300,y=500)

def factorial():
    if en_value.get():
        try:
            natije=math.factorial(int(en_value.get()))
            lb_re.config(text=natije)
            
        except:
            lb_re.config(text='error!')
            
        else:
            history.insert(END,('factorial:',en_value.get(),'=',natije))
 
bt_factorial=Button(win,command=factorial,text='n!',background='black',foreground='white',font=('tamoha',27),width=2)
bt_factorial.place(x=370,y=500)


def sqrt():
    if en_value.get():
        try:
            natije=math.sqrt(int(en_value.get()))
            lb_re.config(text=natije)
            
        except:
            lb_re.config(text='error!')
            
        else:
            history.insert(END,('sqrt:',en_value.get(),'=',natije))
imagesqrt=PhotoImage(file=resource_path('sqrt.png')) 
bt_sqrt=Button(win,command=sqrt,image=imagesqrt,background='white',foreground='black',width=45,borderwidth=0)
bt_sqrt.place(x=300,y=600)

def pi():
    if en_value.get():
        try:
            natije=math.pi(int(en_value.get()))
            lb_re.config(text=natije)
            
        except:
            lb_re.config(text='error!')
            
        else:
            history.insert(END,('pi:',en_value.get(),'=',natije))
imagepi=PhotoImage(file=resource_path('piii.png')) 
bt_pi=Button(win,command=pi,image=imagepi,background='black',foreground='white',width=45)
bt_pi.place(x=370,y=600)

def calcsin():
    if en_value.get():
        try:
            natije=math.sin(int(en_value.get()))
            lb_re.config(text=natije)
            
        except:
            lb_re.config(text='error')
            
        else:
            history.insert(END,('sin:',en_value.get(),'=',natije))
            
            

bt_sin=Button(win,command=calcsin,text='sin',width=2,font=('tamoha',27),background='black',foreground='white')
bt_sin.place(x=5,y=600)



def calccos():
    if en_value.get():
        try:
            natije=math.cos(int(en_value.get()))
            lb_re.config(text=natije)
            
        except:
            lb_re.config(text='error')
            
        else:
            history.insert(END,('cos:',en_value.get(),'=',natije))
            
            

bt_cos=Button(win,command=calccos,text='cos',width=2,font=('tamoha',27),background='black',foreground='white')
bt_cos.place(x=70,y=600)


def calctan():
    if en_value.get():
        try:
            natije=math.tan(int(en_value.get()))
            lb_re.config(text=natije)
            
        except:
            lb_re.config(text='error')
            
        else:
            history.insert(END,('tan:',en_value.get(),'=',natije))
            
            

bt_tan=Button(win,command=calctan,text='tan',width=2,font=('tamoha',27),background='black',foreground='white')
bt_tan.place(x=135,y=600)


def calccot():
    if en_value.get():
        try:
            natije=1/math.tan(int(en_value.get()))
            lb_re.config(text=natije)
            
        except:
            lb_re.config(text='error')
            
        else:
            history.insert(END,('cot:',en_value.get(),'=',natije))
            
            

bt_cot=Button(win,command=calccot,text='cot',width=2,font=('tamoha',27),background='black',foreground='white')
bt_cot.place(x=200,y=600)



    
def parantez1():
    en_value.insert(END,'(')
     
bt_parantez1=Button(win,command=parantez1,text='(',background='black',foreground='white',font=('tamoha',20),width=2)
bt_parantez1.place(x=265,y=208)

def parantez2():
    en_value.insert(END,')')
     
bt_parantez2=Button(win,command=parantez2,text=')',background='black',foreground='white',font=('tamoha',20),width=2)
bt_parantez2.place(x=310,y=208)

mainloop()