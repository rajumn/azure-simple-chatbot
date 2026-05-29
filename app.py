import streamlit as st
from openai import AzureOpenAI
from dotenv import load_dotenv
import os


# ── Load environment variables from .env ──────────────────────────────────────
load_dotenv()

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Azure OpenAI Chat",
    page_icon="🤖",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'IBM Plex Sans', sans-serif;
    }

    /* Dark gradient background */
    .stApp {
        background: linear-gradient(135deg, #0d0d1a 0%, #0a1628 50%, #0d0d1a 100%);
        min-height: 100vh;
    }

    /* Header */
    .chat-header {
        text-align: center;
        padding: 2rem 0 1rem;
    }
    .chat-header h1 {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 1.8rem;
        font-weight: 600;
        color: #00c8ff;
        letter-spacing: 2px;
        margin: 0;
    }
    .chat-header p {
        color: #4a6fa5;
        font-size: 0.85rem;
        letter-spacing: 1px;
        margin-top: 0.3rem;
    }

    /* Status badge */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(0, 200, 100, 0.1);
        border: 1px solid rgba(0, 200, 100, 0.3);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 0.75rem;
        color: #00c864;
        font-family: 'IBM Plex Mono', monospace;
        margin-bottom: 1.5rem;
    }

    /* Chat messages */
    .message-row {
        display: flex;
        gap: 12px;
        margin-bottom: 16px;
        align-items: flex-start;
    }
    .message-row.user { flex-direction: row-reverse; }

    .avatar {
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1rem;
        flex-shrink: 0;
    }
    .avatar.user-avatar  { background: linear-gradient(135deg, #0066cc, #00c8ff); }
    .avatar.bot-avatar   { background: linear-gradient(135deg, #1a1a3e, #2d2d6b); border: 1px solid #00c8ff44; }

    .bubble {
        max-width: 78%;
        padding: 12px 16px;
        border-radius: 16px;
        font-size: 0.92rem;
        line-height: 1.6;
        color: #e8eaf6;
    }
    .user-bubble {
        background: linear-gradient(135deg, #0052a3, #0077dd);
        border-bottom-right-radius: 4px;
        box-shadow: 0 4px 20px rgba(0, 120, 255, 0.2);
    }
    .bot-bubble {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(0, 200, 255, 0.15);
        border-bottom-left-radius: 4px;
        backdrop-filter: blur(10px);
    }

    /* Hide default streamlit stuff */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 1rem; max-width: 760px; }
</style>
""", unsafe_allow_html=True)


# ── Azure OpenAI client ───────────────────────────────────────────────────────
@st.cache_resource
def get_client():
    print("Creating Azure OpenAI client...")
    return AzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01"),
    )


def get_ai_response(client, messages: list) -> str:
    """Send conversation history and return assistant reply."""
    print("Requesting Azure OpenAI response...")
    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o"),
        messages=messages,
        temperature=0.7,
        max_tokens=1000,
    )
    print("Received response from Azure OpenAI.")
    return response.choices[0].message.content


# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful, concise, and friendly AI assistant. "
                "Answer clearly and keep responses well-structured."
            ),
        }
    ]

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="chat-header">
    <h1>⚡ AZURE AI CHAT</h1>
    <p>Powered by Azure OpenAI · GPT-4o</p>
</div>
<div style="text-align:center">
    <span class="status-badge">● CONNECTED</span>
</div>
""", unsafe_allow_html=True)

# ── Render chat history ───────────────────────────────────────────────────────
chat_history = [m for m in st.session_state.messages if m["role"] != "system"]

for msg in chat_history:
    is_user = msg["role"] == "user"
    row_class   = "user" if is_user else "bot"
    bubble_class = "user-bubble" if is_user else "bot-bubble"
    avatar_class = "user-avatar" if is_user else "bot-avatar"
    avatar_icon  = "👤" if is_user else "🤖"

    st.markdown(f"""
    <div class="message-row {row_class}">
        <div class="avatar {avatar_class}">{avatar_icon}</div>
        <div class="bubble {bubble_class}">{msg["content"]}</div>
    </div>
    """, unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

col1, col2 = st.columns([5, 1])
with col1:
    user_input = st.chat_input("Ask me anything…")

# Clear button in sidebar
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    st.markdown("---")
    st.markdown(f"**Endpoint:** `{os.getenv('AZURE_OPENAI_ENDPOINT', 'Not set')[:40]}...`")
    st.markdown(f"**Deployment:** `{os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o')}`")
    st.markdown(f"**API Version:** `{os.getenv('AZURE_OPENAI_API_VERSION', '2024-02-01')}`")
    st.markdown("---")
    st.markdown(f"**Messages:** {len(chat_history)}")
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [st.session_state.messages[0]]  # keep system prompt
        st.rerun()

# ── Handle new message ────────────────────────────────────────────────────────
if user_input and user_input.strip():
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input.strip()})

    # Get AI response
    try:
        client = get_client()
        with st.spinner("Thinking…"):
            reply = get_ai_response(client, st.session_state.messages)
        st.session_state.messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        st.error(f"❌ Azure OpenAI Error: {e}")

    st.rerun()