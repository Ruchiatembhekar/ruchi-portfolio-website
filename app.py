from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'ruchi-portfolio-2024-secret-key'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        subject = request.form.get('subject', 'No Subject')
        message = request.form['message']
        
        # Here you can process the form data
        # For now, we'll just flash a success message
        flash(f'Thank you {name}! Your message has been received. I will get back to you soon!', 'success')
        
        # You could add email sending logic here
        # Or save to database, etc.
        
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

if __name__ == '__main__':
    app.run(debug=True)