
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Meu Portfólio",
    page_icon="",
    layout="wide"
)

# Estilização da página
st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fa;
        color: #263445;
    }

    .block-container {
        max-width: 1050px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: #1e3550 !important;
    }

    .apresentacao {
        background-color: white;
        padding: 35px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-bottom: 25px;
    }

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        border-radius: 7px;
    }

    .stButton button {
        background-color: #245b91;
        color: white;
        border-radius: 7px;
        border: none;
        padding: 8px 22px;
    }

    .stButton button:hover {
        background-color: #19436d;
        color: white;
    }

    hr {
        border-color: #e1e6ed;
    }
</style>
""", unsafe_allow_html=True)

# Cabeçalho
st.title("Meu Portfólio")
st.write("Estudante de Técnico em Informática")

st.divider()

# Apresentação pessoal
col1, col2 = st.columns([1, 3])

with col1:
    pasta = Path(__file__).parent
    imagem = pasta / "foto.png"

    if imagem.exists():
        st.image(str(imagem), width=150)

with col2:
    st.header("Sobre mim")
    st.write("""
    Sou estudante do curso técnico em Informática.
    Tenho interesse pela área de tecnologia e desenvolvimento de sistemas.
    Gosto de aprender coisas novas e conhecer ferramentas que facilitam o dia a dia.
    Durante o curso, venho desenvolvendo conhecimentos em programação e informática.
    Meu objetivo é continuar aprendendo e me preparar para trabalhar na área de tecnologia.
    """)

st.divider()

# Formação acadêmica
st.header("Formação acadêmica")

col1, col2 = st.columns(2)

with col1:
    st.write("**Curso**")
    st.write("Técnico em Informática")

    st.write("**Instituição**")
    st.write("Instituto Federal de Mato Grosso do Sul (IFMS)")

with col2:
    st.write("**Período**")
    st.write("6º semestre")

    st.write("**Disciplinas favoritas**")
    st.write("Programação, Banco de Dados e Desenvolvimento Web")

st.divider()

# Habilidades e interesses
st.header("Habilidades e interesses")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Conhecimentos")
    st.write("""
    - Python e JavaScript
    - HTML e CSS
    - Banco de dados
    """)

    st.subheader("Hobbies")
    st.write("""
    - Jogar videogame
    - Ouvir música
    - Conhecer novas tecnologias
    """)

with col2:
    st.subheader("Objetivos profissionais")
    st.write("""
    Tenho interesse em trabalhar com desenvolvimento de sistemas
    e programação. Gostaria de criar aplicações e soluções
    que possam facilitar as atividades das pessoas.
    """)

st.divider()

# Formulário do visitante
st.header("Conheça o visitante")
st.write("Preencha as informações abaixo.")

with st.form("formulario_visitante"):
    nome = st.text_input("Nome")
    idade = st.number_input("Idade", min_value=0, max_value=120, step=1)

    curso = st.selectbox(
        "Curso de interesse",
        ["Informática", "Desenvolvimento de Sistemas",
         "Redes de Computadores", "Outro"]
    )

    mensagem = st.text_area("Mensagem")

    enviar = st.form_submit_button("Exibir informações")

if enviar:
    st.subheader("Informações do visitante")
    st.write("**Nome:**", nome)
    st.write("**Idade:**", idade)
    st.write("**Curso:**", curso)
    st.write("**Mensagem:**", mensagem)

    if idade >= 18:
        st.success("Visitante maior de idade.")
    else:
        st.info("Visitante menor de idade.")

st.divider()

# Calculadora
st.header("Calculadora")
st.write("Utilize a calculadora para realizar operações matemáticas.")

col1, col2 = st.columns(2)

with col1:
    numero1 = st.number_input("Primeiro número", key="n1")

with col2:
    numero2 = st.number_input("Segundo número", key="n2")

operacao = st.selectbox(
    "Operação matemática",
    ["Adição", "Subtração", "Multiplicação", "Divisão"]
)

if st.button("Calcular"):
    if operacao == "Adição":
        resultado = numero1 + numero2

    elif operacao == "Subtração":
        resultado = numero1 - numero2

    elif operacao == "Multiplicação":
        resultado = numero1 * numero2

    elif operacao == "Divisão":
        if numero2 == 0:
            st.error("Não é possível dividir por zero.")
            resultado = None
        else:
            resultado = numero1 / numero2

    if resultado is not None:
        st.success(f"Resultado: {resultado}")

st.divider()

# Rodapé
st.caption("Portfólio pessoal | Técnico em Informática")
