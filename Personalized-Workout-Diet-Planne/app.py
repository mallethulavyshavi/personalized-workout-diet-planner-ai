from flask import Flask, render_template, request
from model.recommendation import get_recommendation

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    age = int(request.form['age'])
    gender = request.form['gender']
    goal = request.form['goal']

    workout, diet = get_recommendation(age, gender, goal)

    return render_template(
        'result.html',
        workout=workout,
        diet=diet
    )

if __name__ == '__main__':
    app.run(debug=True)