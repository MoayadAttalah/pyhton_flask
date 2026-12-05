# ----------------------------------------
# -- Flask => Intro and Your First Page --
# ----------------------------------------
# - Flask Is Micro Framework Built With Python
# --------------------------------------------
# - HTML
# - CSS
# - JavaScript
# --------------------------------------------

from flask import Flask ,render_template

skills_app = Flask(__name__)

@skills_app.route("/")
def homepage():
  return "hello World!"

@skills_app.route("/Champion")
def Champion():
  return "Champion!"
@skills_app.route("/say/Flask")
def hiFlask():
  return "Hi Flask!" 
@skills_app.route("/say/Michael")
def Michael():
  return "Hi Michael!" 
@skills_app.route("/say/John")
def John():
  return "Hi John!" 
@skills_app.route("/repeat/<number>/<word>")
def repeat(number,word):
  num=int(number)
  return render_template("repeat.html",repeat=num,word=word) 

 

if __name__ == "__main__":
  skills_app.run(debug=True, port=9000)