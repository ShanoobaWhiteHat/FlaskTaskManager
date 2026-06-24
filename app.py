from flask import Flask
from flask import render_template

app=Flask(__name__)
tasks=[]
def read_task():
    file=open("Mytasks.txt","r")
    lines=file.readlines()
    for eachline in lines:
        eachline=eachline.split(".",1)[1]
        tasks.append(eachline)
    file.close()
      


@app.route("/")
def home():
    tasks.clear()
    read_task()
    return render_template("home.html",tasks=tasks)
# this was dynamic html code generation..not needed as we used render template
##    htmlCode="<h1><i>Welcome to Task Manager</i> </h1><br><br><br> <ol>"
##    for task in tasks:
##        htmlCode+="<li>"+task+"</li>"
##    htmlCode+="</ol>"
##    return htmlCode


@app.route("/add/<task>")
def add_task(task):
    tasks.append(task)
    save_task()
    return render_template("home.html",tasks=tasks,message="Your task is added successfully")

@app.route("/view")
def view_task():
    return render_template("home.html",tasks=tasks)

@app.route("/delete/<int:t_index>")
def delete_task(t_index):
    if 0<=t_index<len(tasks):
        tasks.pop(t_index)
        save_task()
        return render_template("home.html",tasks=tasks,message=f"Your recod with index {t_index} is deleted successfully")
    else:
        return render_template("home.html",message="Invalid Index")


def save_task():
    file=open("Mytasks.txt","w")
    for i, task in enumerate(tasks,start=1):
        toWrite=f"{i}.{task}"
        file.write(toWrite)
    file.close()
    return str(tasks)
if __name__=='__main__':
    app.run(debug=True)
   
