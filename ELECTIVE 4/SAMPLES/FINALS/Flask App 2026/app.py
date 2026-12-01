from flask import Flask, url_for, redirect, render_template

app = Flask(__name__)
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/role/<role>')
def role_page(role):
    return render_template("role.html", usr_role = role)
    

@app.route("/user/<username>")
def hello(username):
    age = 22
    addr = "Urdaneta"
    return render_template("home.html", uname = username, age = age, addr = addr)

@app.route("/link")
def link():
    return  redirect(url_for('index', username = "John Robert"))

if __name__ == "__main__":
    app.run(debug=True)