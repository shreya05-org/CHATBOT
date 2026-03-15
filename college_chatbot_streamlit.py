# college_chatbot_streamlit.py
import streamlit as st

st.set_page_config(page_title="College Chatbot", page_icon="🎓")
st.title("🎓 College Chatbot (Rule-Based)")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Function to generate bot response
def get_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "attendance" in user_input:
        return "You need at least 75% attendance to sit for exams."
    elif "assignment" in user_input:
        return "Assignments must be submitted on time via the LMS portal."
    elif "exam" in user_input:
        return "Mid-semester exams start next month. Prepare well!"
    elif "library" in user_input:
        return "The library is open from 9 AM to 8 PM."
    elif "sports" in user_input:
        return "Sports events are held every Friday afternoon."
    elif "fees" in user_input:
        return "Tuition fees can be paid online or at the college fee counter."
    elif "hostel" in user_input:
        return "Hostel rooms are allotted based on merit and availability."
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day at college 🎓"
    else:
        return "Sorry, I don't understand that. Try asking about attendance, exams, or assignments."

# Input box
user_input = st.text_input("You: ", "")

# If user sends a message
if user_input:
    response = get_response(user_input)
    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("Bot", response))

# Display chat messages
for sender, message in st.session_state.messages:
    if sender == "You":
        st.markdown(f"**{sender}:** {message}")
    else:
        st.markdown(f"**{sender}:** {message}")