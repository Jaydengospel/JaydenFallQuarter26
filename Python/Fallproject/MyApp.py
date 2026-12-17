# import the Flask library into this file
from flask import Flask, render_template


reportcard = [
    {
        "name": "legal",
        "grade": "A-",
        "research": "KKRs code states that obeying the law is the foundation, DOJ fine drags them down however"
    },
    {
        "name": "economic",
        "grade": "A",
        "research": "KKR has a mission built on economics and returning money, critics argue that they focus too much on finance"
    },
    {
        "name": "philanthropic",
        "grade": "A+",
        "research": "Program called KKR cares, which offers paid volunteer time, and donates to charity"
    },
    {
        "name": "ethical",
        "grade": "A",
        "research": "KKR holds its employees and investors to its highest integrity, DOJ penalty though"
    },
        
]

# Create a new Flask app named "app"
app = Flask(__name__)

# Create a new home page for our flask app (Website)
@app.route('/') # The route for the home page
def index():
    return render_template("index.html", pillars = reportcard) # Load the index html template

@app.route('/economic') # The route for the home page
def economic():
    # loop through every dictionary in the reportcard list 
    for pillar in reportcard:
        # Check if this is the "economic" dictionary
        if pillar["name"] == "economic":
            # Send only the ethical the economic dictionary to economic html
            return render_template("economic.html", pillar = pillar)

@app.route('/ethical') # The route for the home page
def ethical():
    for pillar in reportcard:
        if pillar["name"] == "ethical":
            return render_template("ethical.html", pillar = pillar)

@app.route('/philanthropic') # The route for the home page
def philanthropic():
    for pillar in reportcard:
        if pillar["name"] == "philanthropic":
            return render_template("philanthropic.html", pillar = pillar)

@app.route('/legal') # The route for the home page
def legal():
    for pillar in reportcard:
        if pillar["name"] == "legal":
          return render_template("legal.html", pillar = pillar)


if __name__ == '__main__':
    app.run(debug=True)