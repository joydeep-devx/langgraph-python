import streamlit as st
from langgraph_database_backend import chatbot , retrieve_all_threads
from langchain_core.messages import HumanMessage
import uuid

# utility functions
def generate_thread_id():
  thread_id = uuid.uuid4()
  return thread_id

def reset_chat():
  thread_id = generate_thread_id()
  st.session_state['thread_id'] = thread_id
  add_thread(st.session_state['thread_id'])
  st.session_state['message_history'] = []

def add_thread(thread_id):
  if thread_id not in st.session_state['chat_threads']:
    st.session_state['chat_threads'].append(thread_id)

def load_conversation(thread_id):
  state = chatbot.get_state(
    config={'configurable': {'thread_id': thread_id}}
  )
  return state.values.get('messages', [])


# ------------------ st.session_state --------------- 
if 'message_history' not in st.session_state:
  st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
  st.session_state['thread_id'] = generate_thread_id()

# bring threads from the database and initialize
if 'chat_threads' not in st.session_state:
  st.session_state['chat_threads'] = retrieve_all_threads()

add_thread(st.session_state['thread_id'])

# Sidebar UI
st.sidebar.title('Langgraph Chatbot')
if st.sidebar.button('New Chat'):
  reset_chat()
st.sidebar.header('My conversations')
for thread_id in st.session_state['chat_threads']:
  if st.sidebar.button(str(thread_id)):
    st.session_state['thread_id'] = thread_id
    messages = load_conversation(thread_id)
    # print(messages)

    temp_messages = []
    for msg in messages:
      if isinstance(msg,HumanMessage):
        role = 'user'
        temp_messages.append({'role' : role , 'content' : msg.content})
      else:
        role = 'assistant'
        temp_messages.append({'role' : role , 'content' : msg.content[0]['text']})
    st.session_state['message_history'] = temp_messages


# {'role' : 'user , 'content' : 'Hi'}
# {'role' : 'assistant' , 'content' : 'Hello'}

# show the history 
for message in st.session_state['message_history']:
  with st.chat_message(message['role']):
    st.text(message['content'])

user_input = st.chat_input("Ask anything")

if user_input:

  # first add the message to message_history
  st.session_state['message_history'].append({'role' : 'user' , 'content' : user_input})
  with st.chat_message('user'):
    st.text(user_input)

  # defin config
  CONFIG = {'configurable' : {'thread_id' : st.session_state['thread_id']}}

  with st.chat_message('assistant'):
    ai_message = st.write_stream(
      message_chunk.text 
      for message_chunk , metadata in chatbot.stream(
        {'messages' : [HumanMessage(content=user_input)]},
        config= CONFIG,
        stream_mode= 'messages'
      )
    )
  st.session_state['message_history'].append({'role' : 'assistant' , 'content' : ai_message})