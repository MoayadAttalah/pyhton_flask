from flask import Flask,render_template,session,redirect,url_for,request

app=Flask(__name__)


app.secret_key="dsnvkjn"


@app.route("/",methods=['GET', 'POST'])
def index():
    if "counter" not in session:
        session["counter"]=0
    if request.method == 'POST':
        bu_function=request.form["bu_function"]
        if bu_function=="0":
            print(bu_function)
            session["counter"]=0
            return render_template("index.html")
            
        elif bu_function=="1":
            print(type(bu_function))
            
            session["counter"]+=1
            return render_template("index.html")
        else:
            print(bu_function)
            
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