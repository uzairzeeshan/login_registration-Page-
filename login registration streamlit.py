import re
import os
import streamlit as st

# Constants
CREDENTIALS_FILE = "user_credentials.txt"

# ---------- Validation Functions ---------- #

def is_valid_username(username):
    pattern = r'^[a-zA-Z][a-zA-Z0-9_.]*@[a-zA-Z]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, username):
        return False
    if username.startswith('@') or username[0].isdigit() or username[0] in '._':
        return False
    if '@.' in username or '..' in username:
        return False
    return True

def is_valid_password(password):
    if len(password) < 6 or len(password) > 16:
        return False
    if (not re.search(r'[A-Z]', password) or
        not re.search(r'[a-z]', password) or
        not re.search(r'[0-9]', password) or
        not re.search(r'[^A-Za-z0-9]', password)):
        return False
    return True

# ---------- File Handling ---------- #

def load_credentials():
    credentials = {}
    if os.path.exists(CREDENTIALS_FILE):
        with open(CREDENTIALS_FILE, 'r') as file:
            for line in file:
                if ':' in line:
                    username, password = line.strip().split(':', 1)
                    credentials[username] = password
    return credentials

def save_credentials(username, password):
    with open(CREDENTIALS_FILE, 'a') as file:
        file.write(f"{username}:{password}\n")

def update_password(username, new_password):
    credentials = load_credentials()
    credentials[username] = new_password
    with open(CREDENTIALS_FILE, 'w') as file:
        for user, pwd in credentials.items():
            file.write(f"{user}:{pwd}\n")

# ---------- Streamlit UI ---------- #

def register_ui():
    st.subheader(" Register New Account")
    username = st.text_input("Enter Email", key="reg_user")
    password = st.text_input("Create Password", type="password", key="reg_pass")

    if st.button("Register"):
        if not is_valid_username(username):
            st.error(" Invalid email format.")
        elif not is_valid_password(password):
            st.warning("Password must be 6–16 chars with uppercase, lowercase, digit, and special character.")
        else:
            credentials = load_credentials()
            if username in credentials:
                st.error(" Username already exists. Try logging in.")
            else:
                save_credentials(username, password)
                st.success(" Registration successful! You can now log in.")

def login_ui():
    st.subheader("Login to Your Account")
    username = st.text_input("Email", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Login"):
        credentials = load_credentials()
        if credentials.get(username) == password:
            st.success(" Login successful! Access granted.")
        else:
            st.error(" Incorrect credentials.")
            st.info("If you forgot your password, go to the 'Forgot Password' section.")

def forgot_password_ui():
    st.subheader(" Forgot Password")
    username = st.text_input("Enter your registered email", key="forgot_user")
    if st.button("Reset Password"):
        credentials = load_credentials()
        if username in credentials:
            new_password = st.text_input("Enter new password", type="password", key="new_pass")
            confirm_password = st.text_input("Confirm new password", type="password", key="confirm_pass")
            if st.button("Update Password"):
                if new_password != confirm_password:
                    st.error(" Passwords do not match.")
                elif not is_valid_password(new_password):
                    st.warning("Password must be 6–16 chars with uppercase, lowercase, digit, and special character.")
                else:
                    update_password(username, new_password)
                    st.success(" Password updated successfully!")
        else:
            st.error("User not found. Please register first.")

# ---------- Main App ---------- #

def main():
    st.title("🧩 Python Registration and Login System")
    st.write("A simple authentication app built with Streamlit and Python file handling.")

    menu = ["Login", "Register", "Forgot Password"]
    choice = st.radio("Select Option", menu)

    if choice == "Login":
        login_ui()
    elif choice == "Register":
        register_ui()
    elif choice == "Forgot Password":
        forgot_password_ui()

if _name_ == "_main_":
    main()
