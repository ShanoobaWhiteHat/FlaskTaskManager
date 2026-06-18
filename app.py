from flask import Flask
from flask import render_template

app=Flask(__name__)
tasks=[]
def read_task():
    file=open("Mytasks.txt","r")
    lines=file.readlines()
    for eachline in lines:
        eachline=eachline[2::]
        tasks.append(eachline)
read_task()

@app.route("/")
def home():
    return render_template("home.html",tasks=tasks)
##    htmlCode="<h1><i>Welcome to Task Manager</i> </h1><br><br><br> <ol>"
##    for task in tasks:
##        htmlCode+="<li>"+task+"</li>"
##    htmlCode+="</ol>"
##    return htmlCode


@app.route("/add/<task>")
def add_task(task):
    tasks.append(task)
    return "Your task is added successfully"

@app.route("/view")
def view_task():
    return str(tasks)

@app.route("/delete/<int:t_index>")
def delete_task(t_index):
    tasks.pop(t_index)
    return str(tasks)
@app.route("/save/")
def save_task():
    file=open("Mytasks.txt","w")
    for i, task in enumerate(tasks,start=1):
        toWrite=f"{i}.{task}\n"
        file.write(toWrite)
    file.close()
    return str(tasks)
if __name__=='__main__':
    app.run(debug=True)
   
