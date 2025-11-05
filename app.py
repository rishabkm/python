# app.py

# 1. Import the Flask class
from flask import Flask

# 2. Create an instance of the Flask application
# __name__ tells Flask where to look for resources
app = Flask(__name__)

# 3. Use the @app.route decorator to tell Flask what URL should trigger the function
# The "/" means the homepage (root URL)
@app.route("/")
def hello_world():
    # 4. The function returns the message to display in the user's browser
    return "<p>Hello, World! I am your first API!</p>"

# 5. This part runs the application if the file is executed directly
if __name__ == "__main__":
    app.run(debug=True)