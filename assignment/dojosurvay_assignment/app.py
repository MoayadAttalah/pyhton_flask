from flask import Flask,render_template,request


app=Flask(__name__)


@app.route("/")
def index():
    return render_template("DojoServay.html")

@app.route("/result",methods=['POST'])
def result():
    username=request.form.get("username","missing name")
    location=request.form.get("location","missing location")
    lang=request.form.get("lang","missing language")
    Comments=request.form.get("Comments","no commentes")
    return render_template("result.html",username=username,location=location,lang=lang,Comments=Comments)
    
    
    

if __name__=="__main__":


    app.run(debug=True,port=9000)
    