import streamlit as st
import re
from utils.validar_email import validar_email
from datetime import date

@st.dialog("Formúla de Cadatro de Alunos", width=True)
def cadastrar_aluno():
    data_minima = date(1900,1,1)
    data_maxima = date.today()

    nome_aluno = st.text_input("Nome do aluno", placeholder="Nome do aluno")
    email_aluno = st.text_input("Nome do aluno", placeholder="email do aluno")
    cpf_aluno = st.text_input(
        "cpf do aluno", 
        placeholder="cpf do aluno",
        max_chars=11
        )
    dataNasc_aluno = st.date_input(
        "data de nascimento do aluno",
        value=data_maxima,
        min_value=data_minima,
        max_value=data_maxima,
        )
    telefone_aluno = st.text_input(
        "telefone do aluno", 
        placeholder="telefone do aluno",
        max_chars=11
        )
    
    cpf_aluno_numeros = re.sub(r"\D", "", cpf_aluno)
    telefone_aluno_numeros = re.sub(r"\D", "", telefone_aluno)
    email_isvalid = validar_email(email_aluno)

    btn_cadastrar = st.button("cadastar")

    if btn_cadastrar:
        st.write(cpf_aluno_numeros)
