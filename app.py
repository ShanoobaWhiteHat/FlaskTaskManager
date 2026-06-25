from flask import Flask
from flask import render_template,request

app=Flask(__name__)

def read_task():
    tasks=[]
    try:   
        
        with open("Mytasks.txt","r") as file:
            lines=file.readlines()
        for eachline in lines:
            eachline=eachline.split(".",1)[1].strip()
            tasks.append(eachline)
    except FileNotFoundError:
        pass
    return tasks
            
      


@app.route("/")
def home():
    tasks=read_task()
    return render_template("home.html",tasks=tasks)
# this was dynamic html code generation..not needed as we used render template
##    htmlCode="<h1><i>Welcome to Task Manager</i> </h1><br><br><br> <ol>"
##    for task in tasks:
##        htmlCode+="<li>"+task+"</li>"
##    htmlCode+="</ol>"
##    return htmlCode

# Changing this and moving into post method
# @app.route("/add/<task>")
@app.route("/add",methods=["POST"])
def add_task():
    task=request.form["task"]
    tasks=read_task()
    tasks.append(task)
    save_task(tasks)
    return render_template("home.html",tasks=tasks,message="Your task is added successfully")

@app.route("/view")
def view_task():
    tasks=read_task()
    return render_template("home.html",tasks=tasks)

@app.route("/delete/<int:t_index>")

def delete_task(t_index):
    tasks=read_task()
    if 0<=t_index<len(tasks):
        tasks.pop(t_index)
        save_task(tasks)
        return render_template("home.html",tasks=tasks,message="Your record  is deleted successfully")
    else:
        return render_template("home.html",message="Invalid Index")


def save_task(tasks):
    with open("Mytasks.txt","w") as file:
        for i, task in enumerate(tasks,start=1):
            toWrite=f"{i}.{task}\n"
            file.write(toWrite)
    
   
if __name__=='__main__':
    app.run(debug=True)
   
