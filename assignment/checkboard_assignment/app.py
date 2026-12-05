from flask import Flask,render_template,request

app=Flask(__name__)





@app.route("/")
@app.route("/<x>")
@app.route("/<x>/<y>")
@app.route("/<x>/<y>/<color1>/<color2>")

def index(x=8,y=8,color1="red",color2="black"):
    rows=int(x)
    cols=int(y)
    return render_template("checkboard.html",rows=rows,cols=cols,color1=color1,color2=color2)

   
    
   

app.run(debug=True,port=9000)