# 🛒 SuperStore - Assistente Virtual JUJU (Atendimento e Triagem)

Este projeto é uma aplicação simples de **Análise de Sentimentos e Triagem de Atendimento**, desenvolvida com foco em NLP (Processamento de Linguagem Natural). A aplicação simula um assistente virtual chamado "JUJU", que lê a mensagem do cliente, analisa o contexto e o humor, e realiza o direcionamento para o setor correto da loja.

## 🚀 Funcionalidades

* **Interface de Chat Natural:** Layout construído com os componentes nativos de chat do Streamlit, simulando uma experiência real de atendimento.
* **Tokenização e Roteamento:** O código quebra a frase do usuário em tokens e busca palavras-chave (ex: "cancelar", "erro", "pagamento") para acionar o setor correspondente:
  * Retenção / Cancelamentos
  * Suporte Técnico
  * Financeiro
* **Análise de Sentimentos Ajustada:** Utiliza o motor **VADER (NLTK)** junto com o **Google Translator** (para processar o português nativo). A régua de polaridade foi customizada para evitar que termos operacionais neutros (como "cancelar") classifiquem o cliente como negativo incorretamente.
* **Painel Admin Discreto:** Uma seção oculta (`st.expander`) que permite visualizar os bastidores do código, mostrando os tokens gerados, o setor ativado e o *score compound* exato do sentimento.

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Streamlit** - Para a construção da interface web e do chat.
* **NLTK (VADER)** - Para o motor de análise de polaridade léxica.
* **Deep Translator** - Para a conversão transparente de PT-BR para EN antes da análise.

## 📦 Como instalar e rodar localmente

1. Clone este repositório para a sua máquina:
```bash
git clone [https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git](https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git)
