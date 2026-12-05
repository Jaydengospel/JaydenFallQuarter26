# import the Flask library into this file
from flask import Flask, render_template


reportcard = [
    {
        "name": "legal",
        "grade": "A-",
        "research": "......"
    },
    {
        "name": "economic",
        "grade": "A-",
        "research": "......"
    },
    {
        "name": "philanthropic",
        "grade": "A-",
        "research": "......"
    },
    {
        "name": "ethical",
        "grade": "A-",
        "research": "......"
    },
        
]

# Create a new Flask app named "app"
app = Flask(__name__)

# Create a new home page for our flask app (Website)
@app.route('/') # The route for the home page
def Index():
    return render_template("index.html",pillars=reportCard) # Load the index html template

@app.route('/economic') # The route for the home page
def Economic():

    return render_template("economic.html")

@app.route('/ethical') # The route for the home page
def ethical():
    # loop through every dictionary in the reportcard list
    for pillar in reportCard:
        # Check if this is the "ethical" dictionary
        if pillar["name"] == "ethical"
         # Send only the ethical dictonary to ethical.html
    return render_template("ethical.html", pillar = pillar)

@app.route('/philanthropic') # The route for the home page
def philanthropic():
    return render_template("philanthropic.html")

@app.route('/legal') # The route for the home page
def legal():
    return render_template("legal.html")
