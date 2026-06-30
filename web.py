import streamlit as st
import function

def read_and_add():
    user_input = st.session_state['add_widget']
    user_input = user_input.strip().title() + "\n"

    if user_input in my_list:
        st.error("Duplicate to-do entry found", icon="🚨")
    else:
        my_list.append(f"{user_input}")
        function.write_as_list(my_list)
        st.session_state['add_widget'] = ''

my_list = function.read_as_list()

st.title("My Web To-Do List")
st.subheader("To-Do List")
st.write("An example of of web app using streamlit")

for item in my_list:
    selected = st.checkbox(item, key=item)
    if selected:
        my_list.remove(item)
        function.write_as_list(my_list)
        del st.session_state[item]
        st.rerun()

st.text_input(label= ' ', placeholder='Enter your to-do here...',
            on_change = read_and_add, key='add_widget')

#for dev only
#st.session_state