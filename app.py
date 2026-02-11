import streamlit as st

st.title("Въвеждане и проверка на отговор")

# Въпрос с текстов отговор
st.write("Как се казва столицата на България?")

answer = st.text_input("Въведи отговора си:")

# Бутон за проверка
if st.button("Провери отговора"):
    if answer.lower() == "софия":
        st.success("Правилен отговор!")
    elif answer == "":
        st.warning("Моля въведи отговор.")
    else:
        st.error("Грешен отговор. Опитай пак.")

st.divider()

# Въвеждане на име
st.write("Как се казваш?")
name = st.text_input("Въведи името си:")

if name:
    st.write("Здравей,", name)

st.divider()

# Проверка на възраст
st.title("Проверка на възраст")

age = st.number_input("На колко години си?", min_value=0, max_value=120)

if st.button("Провери възраст"):
    if age >= 18:
        st.success("Ти си пълнолетен.")
    elif age > 0:
        st.warning("Ти не си пълнолетен.")
    else:
        st.error("Моля въведи валидна възраст.")
