"""
L12 — AI Chat Interface  (STARTER)
=====================================
Run with:
    streamlit run starter.py

Your goal: build a Streamlit chat interface with streaming responses.

Required features:
    1. Sidebar: API key input (type="password"), system prompt text area,
       model selector, Clear button, message count
    2. Chat history in session state (list of {"role": ..., "content": ...})
    3. Full chat display using st.chat_message() for each message
    4. st.chat_input() for user messages
    5. Mock response generator for students without an API key
    6. st.write_stream() to display the streaming response

Key concepts:
    Chat history pattern:
        Store messages as a list in session state:
            [{"role": "user", "content": "Hello"},
             {"role": "assistant", "content": "Hi!"}]
        On every re-run, iterate through ALL messages and re-render them.
        This is why history appears to persist — it's stored in session_state
        and re-drawn each time from scratch.

    st.chat_message(role):
        Context manager that renders a styled chat bubble.
        `with st.chat_message("user"): st.markdown(text)`

    st.chat_input(placeholder):
        Fixed-to-bottom input; returns submitted text or None.

    st.write_stream(generator):
        Renders text from a generator token by token (typewriter effect).
        Returns the complete assembled string when done.
"""

import streamlit as st
import time
import requests

# ── Page config ────────────────────────────────────────────────────────────

st.set_page_config(page_title="AI Chat Interface", page_icon="🤖", layout="centered")

# ── Session state ──────────────────────────────────────────────────────────
# TODO: Initialise "messages" to [] — a list of {"role": ..., "content": ...} dicts
# TODO: Initialise "api_key" to ""
if "messages" not in st.session_state:
    st.session_state.messages = []
if "api_key" not in st.session_state:
    st.session_state.api_key = ""
if "provider" not in st.session_state:
    st.session_state.provider = "Mock"
if "use_python_context" not in st.session_state:
    st.session_state.use_python_context = False
if "use_web_context" not in st.session_state:
    st.session_state.use_web_context = False
if "use_ai_context" not in st.session_state:
    st.session_state.use_ai_context = False

# ── Sidebar ────────────────────────────────────────────────────────────────
# TODO: with st.sidebar:
#   - st.header("Settings")
#   - API key: st.text_input("OpenAI API Key", type="password")
#     Store in st.session_state.api_key
#   - System prompt: st.text_area with a default value
#   - Model: st.selectbox with ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"]
#   - st.divider()
#   - Clear button: if clicked, set messages = [] and st.rerun()
#   - Caption showing message count
with st.sidebar:
    st.header("Settings")

    st.session_state.provider = st.selectbox(
        "API Provider",
        ["Mock", "OpenAI", "Anthropic"],
        index=["Mock", "OpenAI", "Anthropic"].index(st.session_state.provider),
    )

    st.session_state.api_key = st.text_input(
        "API Key",
        type="password",
        value=st.session_state.api_key,
        help="Use an OpenAI or Anthropic API key, or select Mock.",
    )

    st.session_state.system_prompt = st.text_area(
        "System Prompt",
        value=st.session_state.get("system_prompt", "You are a helpful assistant."),
        height=120,
    )

    st.subheader("Context")
    st.session_state.use_python_context = st.checkbox(
        "Include Python expertise", value=st.session_state.use_python_context
    )
    st.session_state.use_web_context = st.checkbox(
        "Include web development context", value=st.session_state.use_web_context
    )
    st.session_state.use_ai_context = st.checkbox(
        "Include AI/ML context", value=st.session_state.use_ai_context
    )

    if st.session_state.provider == "OpenAI":
        model_options = ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"]
    elif st.session_state.provider == "Anthropic":
        model_options = ["claude-3-5-haiku-latest", "claude-3-5-sonnet-latest"]
    else:
        model_options = ["Mock response"]

    if st.session_state.get("model") not in model_options:
        st.session_state.model = model_options[0]

    st.session_state.model = st.selectbox(
        "Model", model_options, index=model_options.index(st.session_state.model)
    )

    st.divider()
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    st.caption(f"Message count: {len(st.session_state.messages)}")

# ── Page title ─────────────────────────────────────────────────────────────
st.title("🤖 AI Chat Interface")

if st.session_state.provider == "Mock":
    st.info("Mock mode is active. Add an API key and select OpenAI or Anthropic to use a real model.")
elif not st.session_state.api_key:
    st.warning(f"Enter a {st.session_state.provider} API key to generate real responses.")

# ── RENDER CHAT HISTORY ───────────────────────────────────────────────────
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


def build_system_prompt() -> str:
    parts = [st.session_state.get("system_prompt", "You are a helpful assistant.")]
    if st.session_state.use_python_context:
        parts.append("Include Python expertise and practical, readable Python examples.")
    if st.session_state.use_web_context:
        parts.append("Include web development context, especially Streamlit, APIs, and frontend/backend integration.")
    if st.session_state.use_ai_context:
        parts.append("Include AI/ML context and explain concepts clearly for a learner.")
    return " ".join(parts)


def mock_response(user_message: str) -> str:
    text = user_message.lower()
    contexts = []
    if st.session_state.use_python_context:
        contexts.append("Python-focused")
    if st.session_state.use_web_context:
        contexts.append("web-development-aware")
    if st.session_state.use_ai_context:
        contexts.append("AI/ML-aware")
    context_label = " and ".join(contexts) if contexts else "general-purpose"

    if "python" in text:
        answer = "A useful Python approach depends on the problem, but clear functions, built-in types, and focused tests are a strong start."
    elif "streamlit" in text:
        answer = "Streamlit turns Python code into an interactive app using widgets, session state, and chat components."
    elif "fastapi" in text:
        answer = "FastAPI can provide a typed, documented API that pairs well with a Streamlit frontend."
    elif any(word in text for word in ("hello", "hi", "hey")):
        answer = "Hello! I am ready to help you with this task."
    else:
        answer = f"I received '{user_message}'. I can turn that prompt into a practical answer using the selected context."

    return f"{answer} This is a {context_label} mock response."


def stream_text(text: str):
    for word in text.split():
        yield word + " "
        time.sleep(0.04)


def generate_real_response(system_prompt: str) -> str:
    history = st.session_state.messages

    if st.session_state.provider == "OpenAI":
        messages = [{"role": "system", "content": system_prompt}]
        messages.extend({"role": item["role"], "content": item["content"]} for item in history)
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {st.session_state.api_key}",
                "Content-Type": "application/json",
            },
            json={"model": st.session_state.model, "messages": messages},
            timeout=30,
        )
        if not response.ok:
            raise RuntimeError(f"OpenAI API error {response.status_code}: {response.text}")
        data = response.json()
        return data["choices"][0]["message"]["content"]

    if st.session_state.provider == "Anthropic":
        anthropic_messages = [
            {"role": item["role"], "content": item["content"]}
            for item in history
            if item["role"] in ("user", "assistant")
        ]
        response = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": st.session_state.api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            },
            json={
                "model": st.session_state.model,
                "max_tokens": 800,
                "system": system_prompt,
                "messages": anthropic_messages,
            },
            timeout=30,
        )
        if not response.ok:
            raise RuntimeError(f"Anthropic API error {response.status_code}: {response.text}")
        data = response.json()
        return "".join(
            block.get("text", "")
            for block in data.get("content", [])
            if block.get("type") == "text"
        )

    return mock_response(history[-1]["content"])


# ── Chat input ─────────────────────────────────────────────────────────────
if prompt := st.chat_input("Ask me anything…"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    system_prompt = build_system_prompt()

    try:
        with st.spinner("Thinking..."):
            if st.session_state.provider == "Mock":
                full_text = mock_response(prompt)
            elif not st.session_state.api_key:
                raise RuntimeError(f"Please enter a {st.session_state.provider} API key.")
            else:
                full_text = generate_real_response(system_prompt)
    except (requests.RequestException, RuntimeError, KeyError, IndexError, ValueError) as exc:
        full_text = f"Could not generate a response: {exc}"

    with st.chat_message("assistant"):
        full_response = st.write_stream(stream_text(full_text))

    st.session_state.messages.append({"role": "assistant", "content": full_response})