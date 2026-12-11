from flask import Flask, render_template, request, redirect
from datetime import datetime
now = datetime.now()
date = now.strftime("%d-%m-%Y %H:%M:%S")
app = Flask(__name__)  

@app.route('/')         
def index():
    return render_template("index.html")

@app.route('/checkout', methods=['GET','POST'])         
def checkout():
    if request.method == "POST":
        strawberry=int(request.form.get("strawberry",0))
        raspberry=int(request.form.get("raspberry",0))
        Apple=int(request.form.get("apple",0))
        num_items=strawberry+raspberry+Apple
        first_name=request.form.get("first_name","")
        last_name=request.form.get("last_name","")
        student_id=request.form.get("student_id","")
        return render_template("checkout.html",strawberry=strawberry,raspberry=raspberry,Apple=Apple,first_name=first_name,last_name=last_name,student_id=student_id,num_items=num_items,date=date)
    return redirect('/')
@app.route('/fruits')         
def fruits():
    return render_template("fruits.html")

if __name__=="__main__":   
    app.run(debug=True)    