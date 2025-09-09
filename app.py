from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return 'Hello World'

@app.route('/info')
def info():
    return 'Hello Kaycee'

if __name__ == '__main__':
    app.run()
