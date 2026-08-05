**C — Contexto**

Um chatbot precisa identificar palavras-chave dentro de uma frase para direcionar o cliente para o setor correto.

**O — Objetivo**

Crie uma lógica que detecte palavras como “cancelar”, “erro” e “pagamento”, tokenize eles, as palavras chaves para verifiacação de quais setores seriam.
lembrando que o chatbot estara atendendo o cliente, entao adicione um verificador de sentimento, identificando por palavras chaves tbm o humor do cliente, positivo ou negativo, para a assim responde lo conforme. 

**S — Estilo**

Código simples e linear, sem funções desnecessárias. Só o essencial para funcionar. Parecer melhor um site de vendas, com a barra de fala do chatbot como se fosse mensagem whatsap  com a barra de avaliação de cliente satisfeito, alem de uma resposta mais profissional como " .....(toda a informação para o cliente como numero, canais de atendimento, redirecionamento pro setor correto) e depois uma frase de obrigado, ajuda do atendimento e etc "  Uma  parte mesmo que mais discreta, mostrando a tokenização, separacao das palavras e como ta verificando qual setor correto, alem de colocar se o cliente da positivo ou negativo mais discreto

**T — Tom**

Direto, com comentários curtos explicando cada bloco de forma facil entendivel que seja acolhedor ao cliente.

**A — Audiência**

clientes

**R — Resultado**

Um único `app.py` com:

- `nltk.download('vader_lexicon')`
- `st.text_area` para entrada
- `st.button` para analisar
- `st.write` mostrando o label e o score
- `requirements.txt` com `streamlit` e `nltk`

aplique um input ao template, esse input precisa receber textos em portugues

e analisar as frases e textos para durecionar o cliente para o setor correto.




<!-- ATIVIDADE 6

PROBLEMÁTICA:

Um chatbot precisa identificar palavras-chave dentro de uma frase para direcionar o cliente para o setor correto.

TAREFA:

Crie uma lógica que detecte palavras como “cancelar”, “erro” e “pagamento”. -->