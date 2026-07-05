from flask import Flask , render_template , request , redirect
import search_helper
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html" , student=None)

@app.route("/search")
def search():
    search_id = request.args.get("id")
    if search_id == None:
        return render_template("search_student.html")
    else:
        result = search_helper.search(search_id)
        return render_template("search_student.html" , student=result)
    
@app.route("/add_student" , methods=["GET", "POST"])
def add_student():
    add_student_name = request.form.get("name")
    add_student_enrollment_number = request.form.get("enrollment_number")
    add_student_stream = request.form.get("stream")
    add_student_major = request.form.get("major")
    add_student_blood_group = request.form.get("blood_group")
    if add_student_name== None:
        return render_template("add_student.html")
    else:
        search_helper.add_student(add_student_name, add_student_enrollment_number, add_student_stream, add_student_major, add_student_blood_group)
        return redirect ("/")
    
@app.route("/remove" , methods=["GET" , "POST"])
def remove():
    search_id = request.args.get("id")
    if request.method == "GET":
        if search_id == None:
            return render_template("remove.html")
        else:
            result = search_helper.search(search_id)
            return render_template("remove.html" , student=result)
    elif request.method == "POST":
        search_id = request.form.get("id")
        id = search_id
        search_helper.remove(id)
        return redirect ("/")

@app.route("/all_students")
def print_all():
    return render_template("all_students.html", students=search_helper.students)




if __name__ == "__main__":
    app.run(debug=True)