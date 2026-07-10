import streamlit as st
import importlib

# Page Configuration
st.set_page_config(
    page_title="Virtual Electrical Machines Lab",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state for navigation if not exists
if 'view' not in st.session_state:
    st.session_state.view = 'login'

def handle_login(username, password):
    if username and password: # Simple mock login
        st.session_state.view = 'dashboard'
        st.rerun()

def handle_logout():
    st.session_state.view = 'login'
    st.rerun()

def render_login():
    st.markdown("<h1 style='text-align: center;'>Virtual Electrical Machines Laboratory</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Department of Electrical and Electronics Engineering</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        with st.form("login_form"):
            st.subheader("Login to Portal")
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Sign In")
            
            if submit:
                handle_login(username, password)

def render_dashboard():
    st.title("Dashboard")
    st.write("Welcome to the Virtual Electrical Machines Laboratory.")
    
    st.markdown("### Available Experiments")
    
    col1, col2 = st.columns(2)
    with col1:
        st.info("**Experiment 9**\n\nVoltage Regulation of Alternator by EMF and MMF Methods.")
        if st.button("Start Experiment 9", key="btn_exp9"):
            st.session_state.view = 'exp9'
            st.rerun()
            
    with col2:
        st.success("**Experiment 13**\n\nDetermination of Transformer Equivalent Circuit from OC and SC Tests.")
        if st.button("Start Experiment 13", key="btn_exp13"):
            st.session_state.view = 'exp13'
            st.rerun()

def render_sidebar():
    with st.sidebar:
        st.title("⚡ VEML")
        st.markdown("---")
        
        if st.button("Dashboard", use_container_width=True):
            st.session_state.view = 'dashboard'
            st.rerun()
            
        if st.button("Exp 9: Alternator Regulation", use_container_width=True):
            st.session_state.view = 'exp9'
            st.rerun()
            
        if st.button("Exp 13: Transformer Tests", use_container_width=True):
            st.session_state.view = 'exp13'
            st.rerun()
            
        st.markdown("---")
        if st.button("Logout", use_container_width=True):
            handle_logout()

def main():
    if st.session_state.view == 'login':
        render_login()
    else:
        render_sidebar()
        
        st.markdown('''
        <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #ddd; padding-bottom: 10px; margin-bottom: 20px;">
            <div>
                <h3 style="margin: 0; padding: 0;">Virtual Electrical Machines Laboratory</h3>
                <small style="color: gray; text-transform: uppercase;">Department of Electrical and Electronics Engineering</small>
            </div>
            <div>
                <span style="background-color: #e0f2fe; color: #0284c7; padding: 5px 10px; border-radius: 15px; font-size: 0.8em; font-weight: bold;">INTERNAL PORTAL</span>
            </div>
        </div>
        ''', unsafe_allow_html=True)
        
        if st.session_state.view == 'dashboard':
            render_dashboard()
        elif st.session_state.view == 'exp9':
            from experiments import exp9
            exp9.render()
        elif st.session_state.view == 'exp13':
            from experiments import exp13
            exp13.render()

if __name__ == "__main__":
    main()
