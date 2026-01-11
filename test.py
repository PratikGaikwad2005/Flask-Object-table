from flask import Flask ,request ,render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('test.html')

@app.route("/login" , methods = ['POST' , 'GET'])
def login():
    if request.method == 'POST':
        userlogin = request.form
        return render_template("table.html" , details = userlogin)

if __name__ == "__main__":
    app.run(debug=True)