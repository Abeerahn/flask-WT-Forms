from flask import Flask, render_template
from forms import ContactForm
app = Flask(__name__)
app.secret_key = 'development key'
@app.route('/', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
# This checks if the form was submitted and if it's valid
    if form.validate_on_submit():
# INDENTED: This runs only when the form is valid
        return render_template('page.html')
# This runs when the page first loads or if validation fails
    return render_template('index.html', form=form)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)