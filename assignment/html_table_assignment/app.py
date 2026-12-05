from flask import Flask,render_template,request

app=Flask(__name__)

USERS=[
    {"firstname":"Moayad","lastname":"Attalah"},
    {"firstname":"John","lastname":"TONEL"},
    {"firstname":"SARA","lastname":"AHMAD"},
    {"firstname":"MICHEL","lastname":"TOM"}
    
]




@app.route("/")
def index():
     return render_template("table.html",pagetitle="html_table",users=USERS)

   
    
   

app.run(debug=True,port=9000)