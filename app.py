import streamlit as st

st.set_page_config(page_title="Calculator", layout="centered")

st.title("Calculator")

# Store expression
if "expression" not in st.session_state:
    st.session_state.expression = ""

# Display
st.text_input(
    "Display",
    st.session_state.expression,
    disabled=True
)

def button_click(value):
    st.session_state.expression += str(value)

def clear_display():
    st.session_state.expression = ""

def calculate():
    try:
        st.session_state.expression = str(eval(st.session_state.expression))
    except:
        st.session_state.expression = "Error"

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

for row in buttons:
    cols = st.columns(4)
    for i, btn in enumerate(row):
        if btn == "=":
            if cols[i].button(btn):
                calculate()
        else:
            if cols[i].button(btn):
                button_click(btn)

st.button("Clear", on_click=clear_display)
