from flask import Flask,render_template,session,redirect,url_for,request

app=Flask(__name__)


app.secret_key="dsnvkjn"


@app.route("/",methods=['GET', 'POST'])
def index():
    if "counter" not in session:
        session["counter"]=0
    if request.method == 'POST':
        action=request.form["action"]
        if action=="0":
            print(action)
            session["counter"]=0
            return render_template("index.html")
            
        elif action=="1":
            print(type(action))
            
            session["counter"]+=1
            return render_template("index.html")
        else:
            print(action)
            
            session["counter"]+=2
            return render_template("index.html")
    else:
        session["counter"]+=1
        return render_template("index.html")
            
                


@app.route("/destroy_sesstion")
def destroy_sesstion():
    session.clear() 
    return"session cleared"

@app.route("/add_one")
def add_one():
    return redirect(url_for('index'))   
    
   

app.run(debug=True,port=9000)