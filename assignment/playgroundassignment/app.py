
from flask import Flask ,render_template

app = Flask(__name__)

@app.route("/")
def homepage():
  return "this is the main route"

@app.route("/play")
def play_1():
  return render_template("level_one.html")

@app.route("/play/<x>")
def play_2(x):
  num=int(x)
  return render_template("level_two.html",repeat=num)
@app.route("/play/<x>/<color>")
def play_3(x,color):
  num=int(x)
  return render_template("level_three.html",repeat=num,color=color)
 

 

if __name__ == "__main__":
  app.run(debug=True, port=9000)