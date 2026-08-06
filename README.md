# 📧 Professional Email Generator

A simple AI-powered Professional Email Generator built using **Python**, **Streamlit**, **LangChain**, and **Groq (Llama 3.1)**.

## 🚀 Features

- Generate professional emails using AI
- Enter Sender, Receiver, Subject, and Purpose
- Choose different Email Types
- Clean and user-friendly interface
- Powered by Llama 3.1 through Groq

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- Groq
- Llama 3.1
- python-dotenv

## 📂 Project Structure

```
Professional_Email_Generator/
│
├── email_generator.py
├── config.py
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Professional_Email_Generator.git
```

Go to the project folder:

```bash
cd Professional_Email_Generator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
GROQ_API_KEY=your_api_key
```

Run the application:

```bash
streamlit run email_generator.py
```

## 📖 How to Use

1. Enter the sender's email.
2. Enter the receiver's email.
3. Enter the email subject.
4. Select the email type.
5. Enter the purpose of the email.
6. Click **Generate Email**.
7. The AI generates a professional email.

## 📸 Output

The application generates a complete professional email with:

- Subject
- Greeting
- Email Body
- Professional Closing

## 👨‍💻 Author

Developed by Safeek Mohamed.