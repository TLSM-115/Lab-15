from flask import Flask, render_template

from flask_bootstrap import Bootstrap4
from flask import Flask

app = Flask(__name__)

bootstrap = Bootstrap4(app)
@app.route('/')
def home():
    return '<p> I like games </p> <br> <p> I like Anime </p> <br> <p> I like Streaming </p>'

@app.route('/Juan')
def Juan():
    return render_template('index.html')

