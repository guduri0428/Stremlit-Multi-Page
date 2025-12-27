import streamlit as st

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():
    if st.button("Log in"):
        st.session_state.logged_in = True
        st.rerun()

def logout():
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.rerun()

login_page = st.Page(login, title="Log in", icon=":material/login:")
logout_page = st.Page(logout, title="Log out", icon=":material/logout:")

cvd = st.Page(
    "Manage Your Vector Database/create_vector_database.py", title="Create Your Vector Database", icon=":material/add:", default=True
)
dvd = st.Page("Manage Your Vector Database/delete_vector_database.py", title="Delete Your Vector Databse", icon=":material/delete:")

fv = st.Page("Manage Your Vectors/fetch_vector.py", title="Fetch Vector", icon=":material/search:")
av = st.Page("Manage Your Vectors/add_vector.py", title="Add Vector", icon=":material/add:")
uv = st.Page("Manage Your Vectors/update_vector.py", title="Update Vector", icon=":material/edit:")
dv = st.Page("Manage Your Vectors/delete_vector.py", title="Delete Vector", icon=":material/delete:")

au = st.Page("Manage Permissions To Your Vector DB/add_user.py", title="Add User", icon=":material/add:")
er = st.Page("Manage Permissions To Your Vector DB/edit_role.py", title="Edit Role", icon=":material/edit:")
ru = st.Page("Manage Permissions To Your Vector DB/remove_user.py", title="Remove User", icon=":material/delete:")

if st.session_state.logged_in:
    st.sidebar.selectbox(
        label="Choose Your Model",
        options=["GPT_4o","GTP-5"],
        placeholder="Choose Your Model",
        index=0,
    )
    st.sidebar.selectbox(
        label="Choose Your Embedding Model",
        options=["GPT_4o","GTP-5"],
        placeholder="Choose Your Mdoel",
        index=0,
    )
    st.sidebar.selectbox(
        label="Choose Your Vector Database",
        options=["Vector DB 1","Vector DB 1"],
        placeholder="Choose Your Vector Database",
        index=0,
    )
    st.sidebar.text_input(
        label="Your API Key",
        type="password",
    )
    st.sidebar.button(
        label="Log out",
        icon=":material/logout:"
    )
    pg = st.navigation(
        {
            "Manage Your Vector Databases": [cvd,dvd],
            "Manage Your Vectors": [fv,av,uv,dv],
            "Manage Permissions To Your Vector DB": [au,er,ru]
            
        },
        position="sidebar",
    )


else:
    st.sidebar.button(
        label="Log In",
        icon=":material/login:"
    )
    pg = st.navigation([login_page])

pg.run()
