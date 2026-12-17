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

import os
import time
from datetime import datetime

import streamlit as st

import api_client
from mock_data import MOCK_TASKS, MOCK_USER, MOCK_TOKEN


def initialize_session_state():
    """Initialize required Streamlit session-state keys with default values."""
    defaults = {
        "token": None,
        "username": None,
        "messages": [],
        "use_mock": False,
        "task_success": None,
        "task_success_until": 0,
        "pending_task_updates": {},
        "perplexity_api_key": os.getenv("PERPLEXITY_API_KEY"),
        "perplexity_model": None,
    }
    for key, default in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default


def load_tasks():
    """Load tasks from mock data or the protected API and return a task list."""
    if st.session_state["use_mock"]:
        return MOCK_TASKS

    with st.spinner("Loading tasks..."):
        tasks, error = api_client.get_tasks(st.session_state["token"])

    if error:
        st.error(error)
    return tasks or []


def stream_mock_response(response: str):
    """Yield mock chat words with a short delay to simulate streaming output."""
    for word in response.split():
        yield word + " "
        time.sleep(0.1)


# ── Step 1: Page configuration ─────────────────────────────────────────────
st.set_page_config(layout="wide", page_title="AI Dashboard", page_icon="🤖")

# ── Step 2: Session state initialisation ───────────────────────────────────
# Initialize session state once, using a helper for organization.
initialize_session_state()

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
    st.markdown(
        """
        <style>
        div[data-testid="stForm"] {
            max-width: 420px;
            margin: 0 auto;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    left_spacer, login_column, right_spacer = st.columns([1, 1, 1])

    with login_column:
        st.markdown("## Welcome to AI Dashboard")
        st.caption("Sign in to manage tasks and chat with the assistant.")

        with st.container(border=True):
            with st.form("login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                use_mock = st.checkbox("Use mock data")
                submitted = st.form_submit_button("Login", width="stretch")

                if submitted:
                    if use_mock:
                        st.session_state["token"] = MOCK_TOKEN
                        st.session_state["username"] = MOCK_USER
                        st.session_state["use_mock"] = True
                        st.rerun()
                    else:
                        with st.spinner("Signing in..."):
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
        st.session_state["pending_task_updates"] = {}
        st.session_state["task_success"] = None
        st.session_state["task_success_until"] = 0
        st.rerun()

    st.divider()

    with st.expander("AI settings", expanded=False):
        st.selectbox(
            "AI provider",
            ["Perplexity Orchestrator"],
            key="ai_provider",
        )
        st.text_input(
            "Perplexity API key",
            type="password",
            key="perplexity_api_key",
            help="Uses PERPLEXITY_API_KEY from your environment when set.",
        )

        catalog_key = api_client.resolve_perplexity_api_key(
            st.session_state.get("perplexity_api_key")
        )
        if catalog_key:
            models, model_error = api_client.get_orchestrator_text_models(catalog_key)
            if model_error:
                st.error(model_error)
            elif models:
                current_model = st.session_state.get("perplexity_model")
                if current_model not in models:
                    st.session_state["perplexity_model"] = models[0]
                st.selectbox(
                    "Model",
                    models,
                    key="perplexity_model",
                )
        else:
            st.caption("Set PERPLEXITY_API_KEY in your terminal or enter a key above.")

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
    tasks = load_tasks()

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
    tasks = load_tasks()

    tasks = tasks or []

    # Task form
    with st.form("task_form"):
        input_col, button_col = st.columns([4, 1])
        with input_col:
            task_name = st.text_input("Task name", label_visibility="collapsed", placeholder="Task name")
        with button_col:
            submitted = st.form_submit_button("Add Task", use_container_width=True)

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
                with st.spinner("Adding task..."):
                    _, error = api_client.create_task(
                        st.session_state["token"], task_name
                    )
                    if error:
                        st.error(error)
                    else:
                        st.session_state["task_success"] = "Task added successfully"
                        st.session_state["task_success_until"] = time.time() + 10
                        st.rerun()

    # Task status checkboxes
    with st.container(border=True):
        st.subheader("Task status")

        for task in tasks:
            task_id = task["id"]
            current_done = bool(task.get("done", task.get("completed", False)))
            checkbox_key = f"tasks_tab_done_{task_id}"

            changed_done = st.checkbox(
                task["title"],
                value=st.session_state["pending_task_updates"].get(task_id, current_done),
                key=checkbox_key,
            )

            if changed_done == current_done:
                st.session_state["pending_task_updates"].pop(task_id, None)
            else:
                st.session_state["pending_task_updates"][task_id] = changed_done

        pending_updates = st.session_state["pending_task_updates"]

        if pending_updates:
            st.caption(f"{len(pending_updates)} task(s) have unsaved changes")

        if st.button("Save changes", width="content"):
            if not pending_updates:
                st.info("No task changes to save")
            else:
                successful_updates = 0

                for task_id, completed in list(pending_updates.items()):
                    task_title = next(
                        (task["title"] for task in tasks if task["id"] == task_id),
                        f"Task {task_id}",
                    )

                    if st.session_state["use_mock"]:
                        task = next(task for task in tasks if task["id"] == task_id)
                        task["done"] = completed
                        successful_updates += 1
                        st.success(f"Updated '{task_title}'")
                        pending_updates.pop(task_id, None)
                    else:
                        with st.spinner(f"Updating '{task_title}'..."):
                            _, error = api_client.update_task(
                                st.session_state["token"],
                                task_id,
                                completed,
                            )
                            if error:
                                st.error(f"Could not update '{task_title}': {error}")
                            else:
                                successful_updates += 1
                                st.success(f"Updated '{task_title}'")
                                pending_updates.pop(task_id, None)

                if successful_updates:
                    st.session_state["task_success"] = f"Updated {successful_updates} task(s) successfully"
                    st.session_state["task_success_until"] = time.time() + 10
                    st.rerun()

@st.fragment(run_every=10)
def show_task_success():
    """Display task success feedback until its expiration time is reached."""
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

        with st.chat_message("assistant"):
            if st.session_state["use_mock"]:
                response = "This is a mock response. It is streaming just like an AI response."
                with st.spinner("Generating mock response..."):
                    streamed_response = st.write_stream(stream_mock_response(response))
            else:
                with st.spinner("Waiting for Perplexity..."):
                    catalog_key = api_client.resolve_perplexity_api_key(
                        st.session_state.get("perplexity_api_key")
                    )
                    model = st.session_state.get("perplexity_model")
                    if not catalog_key:
                        stream, error = None, "Set PERPLEXITY_API_KEY in your environment or enter it in AI settings."
                    elif not model:
                        models, model_error = api_client.get_orchestrator_text_models(catalog_key)
                        stream, error = (None, model_error or "No text-generation model is available for this key.")
                        if models and not model_error:
                            model = models[0]
                            st.session_state["perplexity_model"] = model
                            stream, error = api_client.chat_stream(
                                catalog_key,
                                prompt,
                                model,
                                st.session_state["system_prompt"],
                                st.session_state["messages"][:-1],
                            )
                    else:
                        stream, error = api_client.chat_stream(
                            catalog_key,
                            prompt,
                            model,
                            st.session_state["system_prompt"],
                            st.session_state["messages"][:-1],
                        )

                if error or stream is None:
                    st.error(error or "No response stream was returned.")
                    streamed_response = "I couldn't generate a response."
                    st.markdown(streamed_response)
                else:
                    streamed_response = st.write_stream(stream)

        st.session_state["messages"].append(
            {"role": "assistant", "content": streamed_response}
        )