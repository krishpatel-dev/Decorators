from flask import Flask
# import random

app = Flask(__name__)

# print(random.__name__)
# print(__name__)

@app.route('/')
def hello_world():
    return ('<h1 style="text-align: center">Hello, World!</h1>'
            '<p>This is a paragraph.</p>'
            '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNXNyb3N0MnJ5OWFha2c2cGFmZTQ1eWI4Y2VzNjkzaGpuN3ZjcW5vZyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3oriO0OEd9QIDdllqo/giphy.gif">')

# Different routes using the app.route decorator
@app.route('/bye')
def say_bye():
    return "Bye Tata"

# Creating variable paths and converting the path to a specified data type
@app.route('/username/<name>/<int:number>')
def greet(name, number):
    return f"Hello {name}, you are {number} years old!"

if __name__ == '__main__':
    app.run(debug=True)