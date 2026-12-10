from flask import Flask,render_template,session,redirect,url_for,request
import random
app=Flask(__name__)


app.secret_key="dsnvkjn"


@app.route("/",methods=['GET', 'POST'])
def index():
    result=10
    post=False
    if "random_num" not in session: 
        session["random_num"]=random.randint(1,100)
        result=10
        print(session["random_num"])
    if request.method=="POST":    
        user_guess=int(request.form.get("user_guess",0))
        if user_guess>session["random_num"]:
            result=1
        if user_guess<session["random_num"]:
            result=-1
        if user_guess==session["random_num"]:
            result=0
        post=True               
    return render_template("index.html",result=result,post=post)        
                


@app.route("/destroy_sesstion")
def destroy_sesstion():
    session.clear() 
    return redirect("/")

  
    
   

app.run(debug=True,port=9000)