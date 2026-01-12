import os #for system related utilities
import streamlit as st  #for interface without need of html documents
from huggingface_hub import InferenceClient #to access the model

HF_TOKEN=st.secrets["HF_TOKEN"] #token to access hugging face model
client=InferenceClient("meta-llama/Llama-3.1-8B-Instruct",token=HF_TOKEN) #GET MODEL NAME FROM HUGGING FACE WEBSITE


#Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history=[] #to  store previous chat session
if "journal_entries" not in st.session_state:
    st.session_state.journal_entries=[]  #to store journal enetries
if "mood" not in st.session_state:
    st.session_state.mood=" 🙂 Normal"  #to store mood

#sidebar: Emoji Mood Tracker
st.sidebar.header("🧠 Mood Tracker")
mood=st.sidebar.radio("How are you feeling today?",["🙂 Normal","😢 sad","😡 Angry","😌 Calm","🙏 Grateful","😄 Excited","😔 Disappointed","💔 Hurt"])
st.session_state.mood=mood
st.sidebar.write(f"selected mood: {mood}")

tab1,tab2=st.tabs(["chats","📓 Journal"])

def get_wellness_response(user_message, mood):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a compassionate mental wellness chatbot for students. "
                f"The student is currently feeling {mood}. "
                "Respond with empathy, motivation, and gentle relaxation tips. "
                "End with a soft follow-up question."
            )
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    response = client.chat_completion(
        messages=messages,
        max_tokens=300,
        temperature=0.7,
        top_p=0.9
    )

    return response.choices[0].message.content.strip()


with tab1:
    st.title("🌱 Student Wellness Chatbot")
    st.markdown(
        "Type how you're feeling. I'm here to support you with empathy and encouragement.")
    user_input=st.text_area( "🧠 What's on your mind?", placeholder="e.g., I feel anxious")

    
    if st.button("Send", key="chat_send"):
        if user_input:
            with st.spinner("Thinking with empathy..."):
                bot_response = get_wellness_response(
                    user_input,
                    st.session_state.mood
                )

            st.session_state.chat_history.append(("You", user_input))
            st.session_state.chat_history.append(("Bot", bot_response))

    # Display chat history
    for sender, message in st.session_state.chat_history:
        st.markdown(f"**{sender}:** {message}")

# 📓 Journal Tab
with tab2:
    st.title("📓 Personal Journal")
    st.markdown("Write freely about your thoughts. This is just for you.")

    journal_input = st.text_area(
        "Today's reflection",
        placeholder="Write anything you want..."
    )

    if st.button("Save Entry", key="journal_save"):
        if journal_input:
            st.session_state.journal_entries.append(journal_input)
            st.success("Journal entry saved!")

    if st.session_state.journal_entries:
        st.markdown("### 📘 Your Entries")
        for i, entry in enumerate(st.session_state.journal_entries, 1):
            st.markdown(f"**Entry {i}:** {entry}")