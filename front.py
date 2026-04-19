import streamlit as st

st.set_page_config(
    page_title='Calculadora',
    page_icon='🧮'
)

st.header('Calculadora', width='stretch', text_alignment='center')
n1 = st.number_input('Insira o 1º número', value=0)
n2 = st.number_input('Insira o 2º número', value=0)

col1, col2, col3, col4 = st.columns(4)

with col1:
    soma = st.button('Soma', use_container_width=True)
with col2:
    subtracao = st.button('Subtração', use_container_width=True)
with col3:
    mult = st.button('Multiplicação', use_container_width=True)
with col4:
    div = st.button('Divisão', use_container_width=True)

left, middle, right = st.columns(3, vertical_alignment='center')

with middle:
    if soma:
        st.subheader(n1 + n2, width='stretch', text_alignment='center')
    if subtracao:
        st.subheader(n1 - n2, width='stretch', text_alignment='center')
    if mult:
        st.subheader(n1 * n2, width='stretch', text_alignment='center')
    if div:
        st.subheader(n1 / n2, width='stretch', text_alignment='center')
