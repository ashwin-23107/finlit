from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_dashboard_data, add_expense, get_all_expenses, save_quiz_score
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'super-secret-key-for-finlit'

# Simulated simple session for points and challenges since we don't have user auth yet.
# In a real app this would be in the database per user.
user_points = 0
completed_challenges = set()

# Initialize the database
init_db()

# --- DATA ---
SAVINGS_CHALLENGES = [
    {"id": "save-500", "title": "Save ₹500 This Week", "desc": "Set aside ₹500 from your weekly budget into savings.", "points": 50, "icon": "💰"},
    {"id": "track-7-days", "title": "Track Expenses for 7 Days", "desc": "Log every single expense for a full week.", "points": 40, "icon": "📝"},
    {"id": "no-shopping-3-days", "title": "No Unnecessary Shopping for 3 Days", "desc": "Avoid impulse purchases.", "points": 30, "icon": "🛒"},
    {"id": "reduce-food-delivery", "title": "Reduce Food Delivery", "desc": "Cook at home instead of ordering in.", "points": 45, "icon": "🍳"},
    {"id": "budget-maker", "title": "Create a Monthly Budget", "desc": "Set your income and allocate budgets.", "points": 25, "icon": "📊"},
    {"id": "transport-saver", "title": "Use Public Transport", "desc": "Save on transport costs skipping cabs.", "points": 30, "icon": "🚌"}
]

QUIZ_QUESTIONS = [
    {
        "id": 0,
        "question": "What is the 50/30/20 rule in budgeting?",
        "options": [
            "Save 50%, spend 30%, invest 20%",
            "50% needs, 30% wants, 20% savings",
            "50% rent, 30% food, 20% fun",
            "50% income, 30% taxes, 20% bills"
        ],
        "correctIndex": 1
    },
    {
        "id": 1,
        "question": "What is an emergency fund?",
        "options": [
            "Money set aside for unexpected expenses",
            "A government grant",
            "A type of insurance policy",
            "Money you invest in stocks"
        ],
        "correctIndex": 0
    },
    {
        "id": 2,
        "question": "Which is the best strategy for paying off debt?",
        "options": [
            "Ignore it and hope it goes away",
            "Pay only the minimum every month",
            "Pay more than the minimum and target high-interest debt first",
            "Take another loan to pay it off"
        ],
        "correctIndex": 2
    },
    {
        "id": 3,
        "question": "What is compound interest?",
        "options": [
            "Interest charged only on the original amount",
            "Interest earned on both the principal and accumulated interest",
            "A type of bank fee",
            "Interest that decreases over time"
        ],
        "correctIndex": 1
    }
]

# Provide context to all templates (so base.html can render points)
@app.context_processor
def inject_points():
    return dict(points=user_points)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    data = get_dashboard_data()
    return render_template('dashboard.html', data=data)

@app.route('/expenses', methods=['GET', 'POST'])
def expenses():
    if request.method == 'POST':
        amount = float(request.form['amount'])
        category = request.form['category']
        date = request.form['date']
        description = request.form.get('description', '')
        add_expense(amount, category, date, description)
        flash('Expense added successfully!', 'success')
        return redirect(url_for('expenses'))
    
    all_expenses = get_all_expenses()
    return render_template('expenses.html', expenses=all_expenses)

@app.route('/challenges')
def challenges():
    return render_template('challenges.html', challenges=SAVINGS_CHALLENGES, completed_challenges=completed_challenges)

@app.route('/complete_challenge/<challenge_id>', methods=['POST'])
def complete_challenge(challenge_id):
    global user_points
    if challenge_id not in completed_challenges:
        completed_challenges.add(challenge_id)
        # Find points
        pts = next((c['points'] for c in SAVINGS_CHALLENGES if c['id'] == challenge_id), 0)
        user_points += pts
        flash(f'Challenge completed! You earned {pts} points.', 'success')
    return redirect(url_for('challenges'))

@app.route('/quiz', methods=['GET'])
def quiz():
    return render_template('quiz.html', questions=QUIZ_QUESTIONS)

@app.route('/quiz_submit', methods=['POST'])
def quiz_submit():
    global user_points
    score = 0
    total = len(QUIZ_QUESTIONS)
    for q in QUIZ_QUESTIONS:
        # Get answered index
        ans = request.form.get(f"q_{q['id']}")
        if ans and int(ans) == q['correctIndex']:
            score += 1

    # Give points
    points_earned = score * 10
    user_points += points_earned
    
    save_quiz_score(score, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    
    return render_template('quiz_result.html', score=score, total=total, points_earned=points_earned)

if __name__ == '__main__':
    app.run(debug=True, port=8000)
