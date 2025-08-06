from tkinter import *
from pandas import DataFrame as df
import webbrowser,statistics
from bokeh.plotting import figure,output_file,show


window = Tk()
window.wm_title("CGPA Chart Maker")


semesters = []
tempcgpa = []
#average = statistics.mean(tempcgpa)
cgpas = []
#cgpas.append(average)
data = df(columns=["Semesters","CGPAs"])
data["Semesters"] = semesters
data["CGPAs"] = cgpas

def grader(number):
    if number > 100:
        raise IndexError
    if number >= 70 and number <= 100:
        return 5
    elif number < 70 and number >= 60:
        return 4
    elif number < 60 and number >= 50:
        return 3
    elif number < 50 and number >= 40:
        return 2
    elif number < 40 and number >= 30:
        return 1
    else:
        return 0 

def save():
    semester = semest.get()
    grade = 0
    ind = 0
    thelist = [course1.get(),course2.get(),course3.get(),course4.get(),course5.get(),course6.get(),course7.get(),course8.get(),course9.get(),course10.get(),course11.get(),course12.get()]
    for i in thelist:
        if len(i)> 0:
           i = int(i)
           nv = grader(i)
           grade = nv + grade
           ind = ind + 1
        else:
            pass
    finalcgpa = float(grade/ind)
    finalcgpa = round(finalcgpa,2)
    semesters.append(semester)
    tempcgpa.append(finalcgpa)
    a = statistics.mean(tempcgpa)
    a = round(a, 2)
    cgpas.append(a)
    print(semester)
    print(f'This semester\'s cgpa is {finalcgpa}. The total cgpa is {a}')
    data.to_csv("CGPA_CHART.csv")
    e0.delete(0,END)
    e1.delete(0,END)
    e2.delete(0,END)
    e3.delete(0,END)
    e4.delete(0,END)
    e5.delete(0,END)
    e6.delete(0,END)
    e7.delete(0,END)
    e8.delete(0,END)
    e9.delete(0,END)
    e10.delete(0,END)
    e11.delete(0,END)
    e12.delete(0,END)

def plot():
    p=figure(width=300,height=100,sizing_mode='scale_width',x_range=semesters,y_range=(0,max(cgpas)*1.1),x_axis_label="Semester/Level",y_axis_label='CGPA')
    p.title = 'Student CGPA Graph'

    p.line(semesters,cgpas,line_width=2,color='red',alpha=0.5)
    output_file("cgpa_chart.html")
    #show(p)
    webbrowser.open("cgpa_chart.html")

l0 = Label(window,text="Semester/Level")
l0.grid(row=0,column=0)

l1 = Label(window,text="Course 1")
l1.grid(row=1,column=0)

l2 = Label(window,text="Course 2")
l2.grid(row=1,column=2)

l3 = Label(window,text="Course 3")
l3.grid(row=2,column=0)

l4 = Label(window,text="Course 4")
l4.grid(row=2,column=2)

l5 = Label(window,text="Course 5")
l5.grid(row=3,column=0)

l6 = Label(window,text="Course 6")
l6.grid(row=3,column=2)

l7 = Label(window,text="Course 7")
l7.grid(row=4,column=0)

l8 = Label(window,text="Course 8")
l8.grid(row=4,column=2)

l9 = Label(window,text="Course 9")
l9.grid(row=5,column=0)

l10 = Label(window,text="Course 10")
l10.grid(row=5,column=2)

l11 = Label(window,text="Course 11")
l11.grid(row=6,column=0)

l12 = Label(window,text="Course 12")
l12.grid(row=6,column=2)






semest = StringVar()
e0 = Entry(window,textvariable=semest)
e0.grid(row=0,column=1)

course1 = StringVar()
e1 = Entry(window,textvariable=course1)
e1.grid(row=1,column=1)

course2 = StringVar()
e2 = Entry(window,textvariable=course2)
e2.grid(row=1,column=3)

course3 = StringVar()
e3 = Entry(window,textvariable=course3)
e3.grid(row=2,column=1)

course4 = StringVar()
e4 = Entry(window,textvariable=course4)
e4.grid(row=2,column=3)

course5 = StringVar()
e5 = Entry(window,textvariable=course5)
e5.grid(row=3,column=1)

course6 = StringVar()
e6 = Entry(window,textvariable=course6)
e6.grid(row=3,column=3)

course7 = StringVar()
e7 = Entry(window,textvariable=course7)
e7.grid(row=4,column=1)

course8 = StringVar()
e8 = Entry(window,textvariable=course8)
e8.grid(row=4,column=3)

course9 = StringVar()
e9 = Entry(window,textvariable=course9)
e9.grid(row=5,column=1)

course10 = StringVar()
e10 = Entry(window,textvariable=course10)
e10.grid(row=5,column=3)

course11 = StringVar()
e11 = Entry(window,textvariable=course11)
e11.grid(row=6,column=1)

course12 = StringVar()
e12 = Entry(window,textvariable=course12)
e12.grid(row=6,column=3)

butt = Button(window,text="Close",width=12, command=window.destroy,bg='red')
butt.grid(row=7,column=4)

savebutt = Button(window,text="Save",width=12, command=save,bg='yellow')
savebutt.grid(row=7,column=2)

plotbutt = Button(window, text='Plot',command=plot,bg='green')
plotbutt.grid(row=7,column=0)

window.mainloop()