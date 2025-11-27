import streamlit as st
import random
import warnings
import time
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Snake Water Gun Game", page_icon="rattlesnake.png", layout="wide",initial_sidebar_state="collapsed")   

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# Function to force uppercase input
def to_upper():
    st.session_state.input_username = st.session_state.input_username.upper()




def login():
    if st.session_state.input_username.strip() != "":
        st.session_state.username = st.session_state.input_username
        st.session_state.logged_in = True

        if login:
            msg = st.empty()
            msg.success("Login Snake Water Gun Game")
            time.sleep(3)
            msg.empty()

# Login page
if not st.session_state.logged_in:
    st.text_input("Enter your username:", key="input_username",on_change=to_upper)
    st.button("Login", on_click=login)


# After login
else:
    def game():
        st.sidebar.title(f'Hello **{st.session_state.username}** !......')
        st.sidebar.markdown("--------------------------------")

        page = st.sidebar.radio("Go to page",["Home","Snake water Gun Game","log out"])

        if page == "Home":
            st.write(f"Hello, **{st.session_state.username}**!")
            st.write(" welcome to the Home page")
            st.write("--------------------------------------------------------------------------------")
            st.title('Games list')
            st.write('''
                        - Snake water Gun
                     
''')

            

        elif page == "Snake water Gun Game":
            # Initialize session state
            if "win_count" not in st.session_state:
                st.session_state.win_count = 0
            if "Louse_count" not in st.session_state:
                st.session_state.Louse_count = 0
            your_choice = None
            Computer_choice = random.choice([-1,1,0])

            snake,water,gun = st.columns(3)

            with snake:
                st.header("Snake")
                st.image("snake.jpg",width=250)
                choice1 = st.button("Snake")
                if choice1:
                    your_choice = 1 

            with water:
                st.header("Water")
                st.image("water.jpg",width=250)
                choice2 = st.button("Water")
                if choice2:
                    your_choice = -1
            
            with gun:
                st.header("Gun")
                st.image("gun.jpg",width=250)
                choice3 = st.button("Gun")
                if choice3:
                    your_choice = 0


            
            
            
            yourDict = {
                "s" : 1,
                "w" : -1,
                "g" : 0
            }

            reverse_Dict = {
                1 : "Snake",
                -1 : "Water",
                0 :"Gun"
            }

            st.write("-------------------------------------")
            # st.write(f"you choose {reverse_Dict[your_choice]} and Computer cohoose {reverse_Dict[Computer_choice]}")
            if your_choice is not None:

                st.write(f"**You chose:** {reverse_Dict[your_choice]}")
                st.write(f"**Computer chose:** {reverse_Dict[Computer_choice]}")
                st.write("---")


            if Computer_choice == your_choice:
                msg = st.empty()
                msg.success("its a draw!")
                time.sleep(2)
                msg.empty()


            elif Computer_choice == -1 and your_choice == 1:
                msg = st.empty()
                msg.success("You Win")
                time.sleep(2)
                msg.empty()
                st.session_state.win_count+=1

            elif Computer_choice == -1 and your_choice == 0:
                msg = st.empty()
                msg.success("You Louse")
                time.sleep(2)
                msg.empty()
                st.session_state.Louse_count+=1

            elif Computer_choice == 1 and your_choice == -1:
                msg = st.empty()
                msg.success("You Louse")
                time.sleep(2)
                msg.empty()
                st.session_state.Louse_count+=1

            elif Computer_choice == 1 and your_choice == 0:
                msg = st.empty()
                msg.success("You Win")
                time.sleep(2)
                msg.empty()
                st.session_state.win_count+=1


            elif Computer_choice == 0 and your_choice == -1:
                msg = st.empty()
                msg.success("You Win")
                time.sleep(2)
                msg.empty()
                st.session_state.win_count+=1


            elif Computer_choice == 0 and your_choice == 1:
                msg = st.empty()
                msg.success("You Louse")
                time.sleep(2)
                msg.empty()
                st.session_state.Louse_count+=1


            else:
                msg = st.empty()
                msg.success("somthing went wrong")
                time.sleep(0.5)
                msg.empty()

            st.subheader(f"**{st.session_state.username}**")
            st.write(f"-- Win  : {st.session_state.win_count}")
            st.write(f"-- Lose : {st.session_state.Louse_count}")   





        # log-out page
        elif page == "log out":
            st.write(f"Hello, **{st.session_state.username}**!")
            st.write("Do You want to logout the page!..........")
            st.write("-------------------------------------------------------------------------------------------------------")
            if st.button("Logout"):
                st.session_state.logged_in = False
                st.session_state.username = ""
        


    game()

