# 1. Import the Flask class
from flask import Flask  

# 2. Create an app (like turning on the restaurant)
app = Flask(__name__)  

# 3. Create your first route (like the main entrance "/")
@app.route("/")  
def home():  
    return "<h1>Hello! My first Flask app works 🎉</h1>"  

# 4. Run the app (only if this file is run directly)
if __name__ == "__main__":  
    app.run(debug=True)  
