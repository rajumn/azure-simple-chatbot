# ⚡ Azure OpenAI Chatbot (Streamlit)

A clean, minimal chatbot that connects your local Python environment to **Azure OpenAI** using Streamlit.

---

## 📁 Project Structure

```
azure-openai-chatbot/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .env                # Your actual secrets (never commit this!)
└── README.md
```

---

## 🚀 Quick Setup (3 steps)

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure your Azure credentials

```bash
# Copy the template
cp .env.example .env

# Open .env and fill in your values:
#   AZURE_OPENAI_API_KEY
#   AZURE_OPENAI_ENDPOINT
#   AZURE_OPENAI_DEPLOYMENT_NAME
#   AZURE_OPENAI_API_VERSION
```

### 3. Run the app

```bash
streamlit run app.py
```

Open your browser at **http://localhost:8501** 🎉

---

## 🔑 Where to find your Azure credentials

| Variable | Where to find it |
|---|---|
| `AZURE_OPENAI_API_KEY` | Azure Portal → Your OpenAI Resource → **Keys and Endpoint** |
| `AZURE_OPENAI_ENDPOINT` | Same page → **Endpoint** (e.g. `https://myresource.openai.azure.com/`) |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | Azure OpenAI Studio → **Deployments** → your model name |
| `AZURE_OPENAI_API_VERSION` | Use `2024-02-01` (stable) |

---

## ✨ Features

- 💬 Multi-turn conversation with full chat history
- 🔒 Credentials stored safely in `.env` (never hardcoded)
- 🗑️ Clear chat button in sidebar
- 📊 Live config display in sidebar
- ⚡ Cached Azure client for fast responses

---

## 🛡️ Security Notes

- Add `.env` to your `.gitignore` before pushing to GitHub
- Rotate your API key if you ever accidentally expose it