# 🚗 QuoteIQ – Multi-Agent Insurance Quote Analyzer

QuoteIQ is an **AI-driven multi-agent insurance decision system** that analyzes insurance quotes and automatically determines:

• Driver risk level  
• Customer conversion probability  
• Premium optimization recommendations  
• Final underwriting decision  

The system simulates how **real insurance companies evaluate policies** using multiple specialized agents working together.

---

# 🧠 Problem Statement

Insurance companies process **thousands of quotes daily**.

Underwriters must evaluate:

• Driver risk profile  
• Policy conversion likelihood  
• Competitive pricing  
• Final approval decision  

Manual underwriting is:

❌ Slow  
❌ Expensive  
❌ Inconsistent  

QuoteIQ automates this pipeline using **AI agents** that evaluate quotes instantly.

---

# ⚙️ System Architecture


User Input
│
▼
FastAPI Backend
│
▼
Quote Pipeline
│

┌───────────────┐
│ Agent 1 │
│ Risk Profiler │
└───────────────┘

│
▼

┌─────────────────────┐
│ Agent 2 │
│ Conversion Predictor │
└─────────────────────┘

│
▼

┌───────────────────┐
│ Agent 3 │
│ Premium Advisor │
└───────────────────┘

│
▼

┌───────────────────┐
│ Agent 4 │
│ Decision Router │
└───────────────────┘

│
▼

Final Insurance Decision


---

# 🤖 Multi-Agent System

The pipeline consists of **four intelligent agents**.

---

## Agent 1 — Risk Profiler

Analyzes driver risk based on:

• Driver Age  
• Driving Experience  
• Previous Accidents  
• Previous Citations  

Output:


Risk Tier → Low / Medium / High
Risk Probability Score


---

## Agent 2 — Conversion Predictor

Predicts whether the customer will purchase the policy.

Factors considered:

• Risk tier  
• Quote expiration timing  
• Coverage preference  
• Region  
• Agent type  
• Re-quote behaviour  

Output:


Conversion Probability (%)
Routing Recommendation


---

## Agent 3 — Premium Advisor

Determines whether the **premium price is blocking conversion**.

If needed, the agent recommends:

• Premium reduction  
• Premium increase  
• Alternative coverage option  

Output:


Recommended Premium
Premium Adjustment Type
Explanation


---

## Agent 4 — Decision Router

Combines outputs from all agents to determine final action.

Possible outcomes:


AUTO_APPROVE
AGENT_FOLLOW_UP
ESCALATE_TO_UNDERWRITER


---

# 🖥️ Dashboard

The dashboard allows users to:

• Enter quote details  
• Run the AI pipeline  
• Visualize results  

Displayed insights include:

• Risk Tier  
• Conversion Probability  
• Premium Recommendation  
• Final Decision  

---

# 📂 Project Structure


QuoteIQ
│
├── agents
│ ├── agent_1
│ │ └── risk_assessor.py
│ │
│ ├── agent_2
│ │ └── conversion_agent.py
│ │
│ ├── agent_3
│ │ └── premium_advisor.py
│ │
│ └── agent_4
│ └── decision_agent.py
│
├── pipeline
│ └── quote_pipeline.py
│
├── api
│ └── main.py
│
├── ui_fastapi
│ └── dashboard.html
│
├── src
│
├── requirements.txt
│
├── README.md
│
└── .gitignore


---

# 🚀 Installation

Clone the repository:


git clone https://github.com/yourusername/quoteiq.git


Navigate into the project:


cd quoteiq


Install dependencies:


pip install -r requirements.txt


---

# ▶️ Running the Backend

Start the FastAPI server:


python -m uvicorn api.main:app --reload


Server will start at:


http://127.0.0.1:8000


Open API documentation:


http://127.0.0.1:8000/docs


---

# 🌐 Running the Dashboard

Open the dashboard file:


ui_fastapi/dashboard.html


in your browser.

Ensure the FastAPI backend is running before using the dashboard.

---

# 📊 Example Output


Risk Tier: Low

Conversion Probability: 48.9%

Recommended Premium: $644

Final Decision: OFFER_OPTIMIZED_PREMIUM


---

# 🧪 Example API Request

POST `/analyze`


{
"HH_Vehicles": 2,
"HH_Drivers": 2,
"Driver_Age": 35,
"Driving_Exp": 10,
"Prev_Accidents": 0,
"Prev_Citations": 1,
"Annual_Miles_Mid": 12000,
"Vehicle_Cost_Mid": 25000,
"Salary_Mid": 85000,
"Coverage": "Comprehensive",
"Agent_Type": "EA",
"Region": "West",
"Sal_Range": "80-120k",
"Re_Quote": 1,
"Quoted_Premium": 700,
"Q_Valid_DT": 5
}


---

# 📈 Technologies Used

Python  
FastAPI  
NumPy  
Pandas  
Machine Learning Models  
HTML Dashboard  
Chart.js  

---

# 🎯 Future Improvements

• Real insurance datasets  
• More advanced ML models  
• Real-time quote streaming  
• Agent learning feedback loops  
• Cloud deployment  

---

# 👨‍💻 Author

Developed as part of an **AI Insurance Analytics System**.

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.