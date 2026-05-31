# 🇮🇳 India Government Scheme Checker

An AI-powered web app that instantly tells any Indian citizen which central and state government schemes they are eligible for — based on their age, income, occupation, category, and state.

---

## 🔗 Live Demo

👉 [schemecheckerindia.streamlit.app](https://schemecheckerindia.streamlit.app)

---

## 🚩 The Problem

Most Indians never claim the government schemes they're entitled to — not because they don't qualify, but because they simply don't know these schemes exist. There are hundreds of central and state level schemes covering farmers, students, women, senior citizens, startups, and more.

This tool solves that in seconds.

---

## ✨ Features

- ✅ Covers central + state government schemes
- ✅ Personalized results based on your profile
- ✅ Shows benefit details + how to apply + official portal links
- ✅ Powered by Llama 3.3-70b via Groq API
- ✅ Fast, free, no login required
- ✅ Clean and simple UI

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Web UI |
| Groq API | LLM inference |
| Llama 3.3-70b | AI model (open source) |
| python-dotenv | Secure API key management |
| Streamlit Cloud | Free deployment |

**Total build cost: ₹0**

---

## 🚀 Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/yourusername/scheme-checker.git
cd scheme-checker
```

**2. Create virtual environment**
```bash
py -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Add your API key**

Create a `.env` file in the root folder:
```
GROQ_API_KEY=your_groq_api_key_here
```

Get a free API key at [console.groq.com](https://console.groq.com)

**5. Run the app**
```bash
streamlit run app.py
```

---

## 📸 Screenshots

> Add a screenshot of your app here

---

## 🗺️ Roadmap

- [ ] Add all 28 Indian states
- [ ] Malayalam language support
- [ ] Supabase integration for usage analytics
- [ ] WhatsApp share button
- [ ] Mobile optimized UI
- [ ] Scheme search by keyword

---

## 👨‍💻 Built By

**Ninshad KS** — Cybersecurity practitioner and solo entrepreneur from Kerala.

- 🔗 [LinkedIn](https://linkedin.com/in/ninshad)
- 🐙 [GitHub](https://github.com/ninshad2004)
- 🌐 [Portfolio](https://ninshadks.netlify.app/)

---

## 📄 License

MIT License — free to use, modify and distribute.
