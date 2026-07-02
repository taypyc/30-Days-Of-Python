# let's import the flask
from flask import Flask, render_template, request, redirect, url_for
import os  # importing operating system module
import logging

app = Flask(__name__)
# to stop caching static file
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


@app.route('/')  # this decorator create the home route
def home():
    techs = ['HTML', 'CSS', 'Flask', 'Python']
    name = '30 Days Of Python Programming'
    return render_template('home.html', techs=techs, name=name, title='Home')


@app.route('/about')
def about():
    name = '30 Days Of Python Programming'
    return render_template('about.html', name=name, title='About Us')


@app.route('/result')
def result():
    return render_template('result.html')


@app.route('/post', methods=['GET', 'POST'])
def post():
    name = 'Text Analyzer'
    if request.method == 'GET':
        return render_template('post.html', name=name, title=name)
    if request.method == 'POST':
        content = request.form.get('content')
        if not content:
            return render_template('post.html', name=name, title=name,
                                   error='Please provide content to analyze.'), 400
        return redirect(url_for('result'))


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html', title='Page Not Found'), 404


@app.errorhandler(500)
def internal_server_error(e):
    app.logger.error('Internal server error: %s', e)
    return render_template('500.html', title='Server Error'), 500


if __name__ == '__main__':
    # for deployment
    # to make it work for both production and development
    try:
        port = int(os.environ.get("PORT", 5000))
    except (ValueError, TypeError):
        logging.warning('Invalid PORT value, falling back to 5000')
        port = 5000
    app.run(debug=True, host='0.0.0.0', port=port)
