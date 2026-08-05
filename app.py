import streamlit as st
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from deep_translator import GoogleTranslator
import random
import time

# Baixa o léxico do VADER silenciosamente
nltk.download('vader_lexicon', quiet=True)

# Inicializa o analisador de sentimentos
sia = SentimentIntensityAnalyzer()

# Configuração da página
st.set_page_config(page_title="Loja Virtual", layout="wide")

st.title("🛒 SuperStore - Central de Vendas")
st.write("Bem-vindo! Fale com nosso assistente virtual abaixo para ser direcionado.")
st.divider()

# Cria a memória do chat
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Olá! Eu sou o JUJU 🤖, seu assistente virtual. Como posso te ajudar hoje? Estou de prontidão!"}
    ]

# Puxa o histórico e desenha as mensagens antigas na tela
for message in st.session_state.messages:
    avatar_icon = "🤖" if message["role"] == "assistant" else "👤"
    with st.chat_message(message["role"], avatar=avatar_icon):
        st.markdown(message["content"])

# Barra de digitação do chat
if prompt := st.chat_input("Digite sua mensagem aqui pro JUJU..."):
    
    # 1. Mostra a mensagem do usuário
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Simula o JUJU "pensando" com uma animação na tela
    with st.spinner("O JUJU 🤖 está analisando sua mensagem com carinho..."):
        time.sleep(1.5)
        
        # Processamento e Tokenização
        texto_limpo = prompt.lower()
        tokens = texto_limpo.split()
        
        # Lógica de direcionamento
        setor = "Atendimento Geral"
        if "cancelar" in tokens or "cancelamento" in tokens:
            setor = "Retenção / Cancelamentos"
        elif "erro" in tokens or "falha" in tokens or "problema" in tokens:
            setor = "Suporte Técnico"
        elif "pagamento" in tokens or "boleto" in tokens or "fatura" in tokens:
            setor = "Financeiro"
            
        # Sentimento
        texto_en = GoogleTranslator(source='pt', target='en').translate(texto_limpo)
        resultado = sia.polarity_scores(texto_en)
        score = resultado['compound']
        
        # Régua de sentimento alargada pra engolir palavras como "cancelar" no neutro
        if score >= 0.25:
            humor = "Positivo"
        elif score <= -0.25:
            humor = "Negativo"
        else:
            humor = "Neutro"
            
        # Resposta profissional e fofa do JUJU
        protocolo = random.randint(100000, 999999)
        resposta_profissional = f"""
        Bip Bop! ✨ Entendido! 
        
        Eu já verifiquei tudo aqui e vou te encaminhar rapidinho para os meus amigos humanos do setor de **{setor}**, tá bom? Eles vão cuidar disso pra você com toda a atenção!
        
        📞 **Canais de Atendimento:** 0800-123-4567
        🕒 **Horário:** Seg a Sex, das 8h às 18h
        📝 **Seu Protocolo:** {protocolo}
        
        Muito obrigado por chamar! Fico muito feliz em ajudar. 💙
        """
        
    # 2. Mostra a resposta do JUJU
    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(resposta_profissional)
        
        # Parte técnica escondida 
        with st.expander("🔍 Ver Detalhes do Sistema (Admin)"):
            st.write("**1. Tokenização:**", tokens)
            st.write(f"**2. Setor:** `{setor}`.")
            st.write(f"**3. Humor Detectado:** **{humor}** (Score: {score}).")
            
        # Barra de avaliação do cliente
        st.write("---")
        st.radio(
            "O JUJU te ajudou direitinho? Avalie o atendimento:", 
            ["⭐⭐⭐⭐⭐ Excelente", "⭐⭐⭐ Razoável", "⭐ Ruim"], 
            horizontal=True, 
            key=f"aval_{protocolo}"
        )

    # Salva a resposta na memória
    st.session_state.messages.append({"role": "assistant", "content": resposta_profissional})