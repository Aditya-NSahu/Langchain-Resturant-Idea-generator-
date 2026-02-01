🦜 Langchain Restaurant Idea Generator

Generate creative restaurant concepts using LangChain and OpenAI! 🍽️✨

This project is a simple web app built with Python, Streamlit, and LangChain that uses large language models (LLMs) to create unique restaurant ideas (names, themes, concept descriptions, etc.) based on user input.

🚀 Features

🤖 AI-powered Idea Generation – Enter keywords (cuisine, vibe, region, etc.) and get creative restaurant concepts.

🔗 Uses LangChain for chaining prompts and handling conversational flows with LLMs.

🖥️ User interface built with Streamlit for easy interaction.

💡 Lightweight and easy to extend into more complex LLM applications.

🧠 Tech Stack
Component	Tech
Language Model	OpenAI (GPT-based)
LangChain	Prompt chaining & logic
UI	Streamlit
Backend	Python
🧾 Installation

Clone the repository

git clone https://github.com/Aditya-NSahu/Langchain-Resturant-Idea-generator-
cd Langchain-Resturant-Idea-generator-


Create a Python virtual environment (optional but recommended)

python3 -m venv venv
source venv/bin/activate


Install dependencies

pip install -r requirements.txt


Set your API key
Create a .env file and add:

OPENAI_API_KEY=your_openai_api_key_here

🧩 Usage

Run the app locally:

streamlit run app.py


In the browser UI:

Enter a cuisine type, theme, or idea seed (e.g., “Italian fusion with a beach theme”).

Click Generate.

Get creative restaurant concepts with names and descriptions.

🛠️ How It Works

This project typically includes:

app.py – The Streamlit interface where users input their prompts.

langchain_helper.py – LangChain logic for building prompt templates and calling the LLM.

requirements.txt – Python dependencies (e.g., langchain, openai, streamlit).

LangChain orchestrates the LLM using structured prompt templates and passes data between chains to produce cohesive outputs.

💡 Example Input & Output

Input:
“Create a trendy vegan restaurant concept in Bangalore”

Output:

Name: Green Lantern Bistro

Concept: A chic plant-based restaurant offering fusion vegan dishes with local spices, minimalist décor, & eco-friendly service.

(Actual output depends on your language model and prompt design.)

🙌 Contributing

Want to add features like full menu generation or image support?

Fork the repo.

Create a new branch: git checkout -b feature/awesome-feature

Commit and push.

Open a pull request.

📄 License

This project is MIT Licensed.
