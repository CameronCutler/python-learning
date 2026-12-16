"""
Module 6 Project — AI Dashboard  (STARTER)
==========================================
Run with:
    # Start the backend (when ready):
    uvicorn backend:app --reload --port 8000

    # Start the Streamlit app:
    streamlit run app.py

Your goal: build a full Streamlit dashboard with authentication,
task management, data visualisation, and an AI chat feature.

Required sections (each marked with # TODO):
    1. Authentication — login form, JWT in session state, logout
    2. Dashboard view — metrics, task list, chart
    3. Data interaction — add task form, complete task buttons
    4. AI chat feature — chat history, mock responses, streaming
    5. Layout — sidebar, tabs, metrics, error messages

Import the API functions from api_client.py (not requests directly).
Use mock_data.py to test the UI while the backend is being built.
"""

from anyio import sleep
import streamlit as st
from mock_data import MOCK_TASKS, MOCK_STATS, MOCK_USER, MOCK_TOKEN
import api_client
from datetime import datetime, time
import time

# ── Step 1: Page configuration ─────────────────────────────────────────────
st.set_page_config(layout="wide", page_title="AI Dashboard", page_icon="🤖")

# ── Step 2: Session state initialisation ───────────────────────────────────
# Initialise all session state keys you will need:
if "token" not in st.session_state:
    st.session_state["token"] = None
if "username" not in st.session_state:
    st.session_state["username"] = None
if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "use_mock" not in st.session_state:
    st.session_state["use_mock"] = False
if "task_success" not in st.session_state:
    st.session_state["task_success"] = None
if "task_success_until" not in st.session_state:
    st.session_state["task_success_until"] = 0

# ════════════════════════════════════════════════════════════════════════════
# SECTION A — AUTHENTICATION
# ════════════════════════════════════════════════════════════════════════════
# Auth gate — if no token, show login form and st.stop()
#
# Login form should:
#   - Have username + password fields
#   - Have a "Use Mock Data" checkbox (sets token = MOCK_TOKEN, username = MOCK_USER)
#   - On real login: call api_client.login(username, password)
#   - Store token + username in session state on success
#   - Show st.error on failure
#   - Call st.rerun() after successful login
if not st.session_state["token"]:
    st.markdown("## Welcome to AI Dashboard")
    st.caption("Sign in to manage tasks and chat with the assistant.")

    with st.container(border=False):
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            use_mock = st.checkbox("Use mock data")
            submitted = st.form_submit_button("Login", use_container_width=True)

            if submitted:
                if use_mock:
                    st.session_state["token"] = MOCK_TOKEN
                    st.session_state["username"] = MOCK_USER
                    st.session_state["use_mock"] = True
                    st.rerun()
                else:
                    token, error = api_client.login(username, password)
                    if token:
                        st.session_state["token"] = token
                        st.session_state["username"] = username
                        st.session_state["use_mock"] = False
                        st.rerun()
                    else:
                        st.error(error)

    st.stop()

# ════════════════════════════════════════════════════════════════════════════
# SECTION B — SIDEBAR
# ════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 🤖 AI Dashboard")

    with st.container(border=True):
        st.caption("Signed in as")
        st.markdown(f"**{st.session_state['username']}**")

    if st.button("Logout", use_container_width=True):
        st.session_state["token"] = None
        st.session_state["username"] = None
        st.session_state["messages"] = []
        st.session_state["use_mock"] = False
        st.rerun()

    st.divider()

    with st.expander("AI settings", expanded=False):
        st.text_input("OpenAI API key", type="password", key="openai_api_key")
        st.text_area(
            "System prompt",
            value="You are a helpful AI assistant.",
            key="system_prompt",
        )

    st.caption("Task and chat workspace")

# ════════════════════════════════════════════════════════════════════════════
# SECTION C — MAIN CONTENT (tabs)
# ════════════════════════════════════════════════════════════════════════════
#  Create 3 tabs: "📊 Dashboard", "✅ Tasks", "🤖 AI Chat"
with st.container(border=False):
    tab_dash, tab_tasks, tab_chat = st.tabs(["📊 Dashboard", "✅ Tasks", "🤖 AI Chat"])

# ── TAB 1: Dashboard ──────────────────────────────────────────────────────
#  with tab_dash:
#   - Load tasks (or use MOCK_TASKS if in mock mode)
#   - Show 3 st.metric() in 3 columns: total, done, pending
#   - Show st.dataframe() with task data
#   - Show a bar chart of done vs pending
with tab_dash:
    if st.session_state["use_mock"]:
        tasks = MOCK_TASKS
    else:
        tasks, error = api_client.get_tasks(st.session_state["token"])
        if error:
            st.error(error)

    tasks = tasks or []

    done = sum(1 for task in tasks if task.get("done", task.get("completed", False)))
    total = len(tasks)
    pending = total - done

    col1, col2, col3 = st.columns(3)
    col1.metric("Total", total)
    col2.metric("Done", done)
    col3.metric("Pending", pending)

    st.dataframe(tasks)

    st.bar_chart({"Done": [done], "Pending": [pending]})

# ── TAB 2: Tasks ──────────────────────────────────────────────────────────
# with tab_tasks:
#   - Add task form (POST to API or append to mock data)
#   - Task list with Complete buttons (PATCH to API or update mock)
#   - Error handling for API failures

with tab_tasks:
    if st.session_state["use_mock"]:
        tasks = MOCK_TASKS
    else:
        tasks, error = api_client.get_tasks(st.session_state["token"])
        if error:
            st.error(error)

    tasks = tasks or []

    # Task form
    with st.form("task_form"):
        task_name = st.text_input("Task name")
        submitted = st.form_submit_button("Add Task")
        if submitted:
            if st.session_state["use_mock"]:
                MOCK_TASKS.append({
                    "title": task_name,
                    "id": len(MOCK_TASKS) + 1,
                    "created_at": datetime.now().strftime("%Y-%m-%d"),
                    "done": False,
                })
                st.session_state["task_success"] = "Task added successfully"
                st.session_state["task_success_until"] = time.time() + 10
                st.rerun()    
            else:
                _, error = api_client.create_task(
                    st.session_state["token"], task_name
                )
                if error:
                    st.error(error)
                else:
                    st.session_state["task_success"] = "Task added successfully"
                    st.session_state["task_success_until"] = time.time() + 10
                    st.rerun()

@st.fragment(run_every=10)
def show_task_success():
    if st.session_state["task_success"]:
        if time.time() < st.session_state["task_success_until"]:
            st.success(st.session_state["task_success"])
        else:
            st.session_state["task_success"] = None
            st.session_state["task_success_until"] = 0

show_task_success()

# ── TAB 3: AI Chat ────────────────────────────────────────────────────────
# with tab_chat:
#   - Render chat history (st.chat_message for each message)
#   - st.chat_input for user messages
#   - Mock response generator or real OpenAI call
#   - st.write_stream for streaming display
#   - Append both user and assistant messages to session state

with tab_chat:
    for message in st.session_state["messages"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Your message"):
        st.session_state["messages"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        if st.session_state["use_mock"]:
            time.sleep(1)
            response = "This is a mock response."
        else:
            response, error = api_client.chat(
                st.session_state["openai_api_key"], prompt
            )
            if error:
                st.error(error)
                response = "I couldn't generate a response."
        st.session_state["messages"].append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)