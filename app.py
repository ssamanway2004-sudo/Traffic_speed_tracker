from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

# 🔴 FIXED: about page now loads HTML file
@app.route('/about')
def about():
    return render_template('about.html')

# 🔴 FIXED: contact page now loads HTML file
@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/tracker', methods=['GET', 'POST'])
def tracker():
    speed = None
    if request.method == 'POST':
        distance = float(request.form.get('distance', 0))
        time = float(request.form.get('time', 1))
        if time != 0:
            speed = round(distance / time, 2)
    return render_template('tracker.html', speed=speed)

if __name__ == "__main__":
    app.run(debug=True, port=5020)
