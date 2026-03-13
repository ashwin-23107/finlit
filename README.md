# 📚 Digital Financial Literacy Assistant

A gamified web application designed to improve financial literacy by teaching users budgeting, saving habits, and expense awareness.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📊 **Dashboard** | Income, expense & savings overview with Chart.js doughnut chart |
| 💸 **Expense Tracker** | Add, view, and delete expenses by category |
| 💡 **Budget Advisor** | Rule-based tips based on your spending patterns |
| 🏆 **Savings Challenges** | Complete challenges, earn points, unlock levels |
| ❓ **Financial Quiz** | 12 multiple-choice questions with scoring |
| 🎮 **Gamification** | Points, levels (Beginner → Finance Master), badges |

---

## 🛠️ Tech Stack

- **HTML5** — Semantic page structure  
- **CSS3** — Responsive design with CSS variables and animations  
- **JavaScript (Vanilla)** — All application logic  
- **Chart.js** — Doughnut chart on the dashboard  
- **localStorage** — Client-side data persistence  

No backend, no build tools, no dependencies to install.

---

## 🚀 How to Run

1. **Download / clone** this folder.
2. Open **`index.html`** in any modern web browser (Chrome, Firefox, Edge).
3. That's it! The app runs entirely in the browser.

> Sample data is auto-generated on first visit so the dashboard isn't empty.

---

## 📁 Folder Structure

```
financial-literacy-assistant/
├── index.html            ← Landing page
├── dashboard.html        ← Dashboard with charts & advisor
├── expenses.html         ← Expense tracker
├── challenges.html       ← Savings challenges
├── quiz.html             ← Financial quiz
├── css/
│   └── style.css         ← All styles & responsive design
├── js/
│   ├── app.js            ← Shared init, categories, utilities
│   ├── storage.js        ← localStorage wrapper (CRUD)
│   ├── dashboard.js      ← Dashboard logic & Chart.js
│   ├── expenses.js       ← Expense form & list
│   ├── challenges.js     ← Challenge completion & points
│   └── quiz.js           ← Quiz engine & scoring
├── data/
│   ├── questions.js      ← Quiz question bank
│   └── challenges.js     ← Challenge definitions
├── components/
│   ├── navbar.js         ← Reusable navigation bar
│   └── card.js           ← Reusable card components
├── assets/
│   ├── icons/
│   └── images/
└── README.md             ← This file
```

---

## ✏️ How to Modify

### Add a new expense category
Open `js/app.js` → find the `CATEGORIES` object → add a new entry:
```js
const CATEGORIES = {
  // ...existing categories...
  Health: { emoji: "🏥", color: "#E91E63" },
};
```

### Add a new quiz question
Open `data/questions.js` → add an object to the `QUIZ_QUESTIONS` array:
```js
{
  question: "Your question here?",
  options: ["Option A", "Option B", "Option C", "Option D"],
  correctIndex: 0  // index of the correct answer
}
```

### Add a new savings challenge
Open `data/challenges.js` → add an object to `SAVINGS_CHALLENGES`:
```js
{
  id: "unique-id",
  title: "Challenge Title",
  description: "What the user needs to do.",
  goal: 5,
  points: 30,
  icon: "🎯"
}
```

### Change the colour theme
Open `css/style.css` → edit the `:root` variables at the top of the file.

### Change budget advisor rules
Open `js/dashboard.js` → find `renderBudgetAdvisor()` → add/edit `if` conditions.

---

## 🔮 Future Improvements

- 🤖 **AI Financial Advisor** — Use an LLM API for conversational money advice  
- 🏦 **Bank API Integration** — Fetch real transactions from banking APIs  
- 📈 **Investment Simulator** — Practice stock/mutual-fund investing risk-free  
- 📱 **Mobile App Version** — Convert to a PWA or React Native app  
- 🔐 **User Login System** — Authentication for multi-device syncing  
- ☁️ **Cloud Database** — Store data in Firebase or Supabase  
- 📆 **Monthly Reports** — Auto-generated spending reports  
- 👥 **Social Challenges** — Compete with friends on savings goals  

---

## 📜 License

This project is open-source and free to use for educational purposes.

---

*Built with ❤️ for financial education and college projects.*
