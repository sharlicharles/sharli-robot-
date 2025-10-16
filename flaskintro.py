from flask import Flask
app=Flask(__name__)

@app.route('/')
def home():
    return " about HOME PAGE"

@app.route('/about')
def about():
    return " about HOME PAGE"


if __name__=="__main__":
    app.run(debug=True)