from flask import Flask,render_template,request,redirect,session
import random
from datetime import datetime
app=Flask(__name__)
app.secret_key="uyviovuiocuy52347_&fuvk"
now = datetime.now()
formatted = now.strftime("%d-%m-%Y %H:%M:%S")



@app.route("/")
def index():
    if "gold" not in session:
        session["gold"]=0 
         
    if "message" not in session:
            session["message"]=""
    

                            
                  
    return render_template("index.html",gold_value=session["gold"],message=session["message"])

   

@app.route("/process_money",methods=["POST"])
def process_money():   
    place=request.form.get("place","")
    if place not in ["Farm","Cave","House","Casino"]:
        return f"entry error you are not digging from Farm or Cave or House or Casino"
    
    if place=="Farm":
        x=random.randint(10,20)
        
        session["gold"]+=x
        session["message"]=f"you have earned {x} at {formatted} "
    elif place=="Cave":
        x=random.randint(5,10)
       
        session["gold"]+=x
        session["message"]=f"you have earned {x} at {formatted}"
        
        
        
    elif place =="House":
        x=random.randint(2,5)
        
        session["gold"]+=x
        session["message"]=f"you have earned {x} at {formatted} "
        
        
        
    else:
        x=random.randint(-50,50)
        
        session["gold"]+=x
        if x>=0:
            session["message"]=f"you have earned {x} at {formatted} "
        
        else:  
            session["message"]=f"you have lost {x} at {formatted} "  
        
        
    return redirect("/")  

@app.route("/restart")
def restart():
    session.clear()
    return redirect("/")  
   

if __name__ == "__main__":
    app.run(debug=True)