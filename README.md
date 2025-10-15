# 🚀 Startup Idea Validator

An AI-powered web app built with **Streamlit** and **Ollama (local LLM)** that helps you evaluate and refine startup ideas.  
Just enter your concept, and the app gives you instant feedback on **market potential**, **competition**, **feasibility**, and **execution strategy** — all powered by a local large language model.

---

## 🧠 Features

- 🪄 LLM-based startup idea analysis (runs **fully offline** via Ollama)
- 📊 Evaluation across market, product, and feasibility dimensions  
- 💡 Actionable insights to improve your idea  
- ⚙️ Simple, interactive UI with Streamlit  
- 🔐 OpenAI integration available (commented out for now)

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Streamlit**
- **Ollama** (local LLM runtime)
- **dotenv** (for optional OpenAI setup)

---

## ⚙️ Setup Instructions

### 1️⃣ Clone this repository
```bash
git clone https://github.com/anuraagmazumdar/startup-idea-validator.git
cd startup-idea-validator
```

### 2️⃣ Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # For Mac/Linux
# .\venv\Scripts\activate  # For Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Install and set up Ollama

Download Ollama (free, local LLM runtime) from 👉 https://ollama.com/download

Once installed, verify it works:
```bash
ollama run llama3
```

💡 You can replace `llama3` with any supported local model like `mistral`, `phi3`, etc.

### 5️⃣ (Optional) Use OpenAI Instead

If you want to use OpenAI models instead of Ollama, uncomment the OpenAI code sections in `validator.py` and create a `.env` file:
```bash
OPENAI_API_KEY=your_api_key_here
```
The `.env` file is ignored in Git for security.

### 6️⃣ Run the app
```bash
streamlit run app.py
```
Your app will open in your browser at `http://localhost:8501`

---

## 🧠 Example Use Case

### Input:
"A platform that connects freelance fitness trainers with home clients in small cities."

### Output (sample):

- Market Viability: High potential in tier-2 & tier-3 cities.
- Competition: Low direct competition, but indirect from online fitness apps.
- Feasibility: Moderate — requires verification & scheduling system.
- Suggested Improvement: Add trainer rating system and recurring package options.

---

### 🚧 Roadmap (Future Improvements)
- Add scoring for each evaluation dimension
- Save & compare multiple ideas
- Generate competitor analysis charts
- Add export as PDF feature
- Option to switch seamlessly between Ollama and OpenAI

---

### 🤝 Contributing
Pull requests are welcome!
For major changes, please open an issue first to discuss what you’d like to change.
