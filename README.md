# CineBot - Chatbot de Cinema via Sockets

Este projeto foi desenvolvido como parte do desafio da disciplina de Redes de Computadores da Unisinos, semana 5. O objetivo é criar um chatbot simples utilizando sockets, onde o servidor atua como o bot e os clientes são os usuários que interagem com ele.

## Desafio

Desenvolver um chatbot para um estabelecimento à escolha. Neste projeto, o bot representa um **cinema**, respondendo perguntas frequentes dos clientes sobre filmes em cartaz, preços, horários e outras informações.

A comunicação entre cliente e servidor é feita via TCP/IP, utilizando sockets em Python. O servidor (chatbot) possui uma base de perguntas e respostas pré-cadastradas. Caso a pergunta do usuário não seja reconhecida, o bot responde com uma mensagem padrão.

## Funcionalidades

- **Servidor (CineBot):** Aguarda conexões de clientes e responde perguntas sobre o cinema.
- **Cliente:** Permite ao usuário enviar perguntas e receber respostas do CineBot.
- **Base de conhecimento:** Perguntas e respostas pré-definidas.
- **Comunicação síncrona:** Apenas um cliente por vez pode ser atendido.

## Como executar

1. **Clone o projeto ou baixe os arquivos.**
2. **Execute o servidor:**
   ```bash
   python servidor.py
   ```
3. **Em outro terminal, execute o cliente:**
   ```bash
   python cliente.py
   ```
4. **Interaja com o CineBot digitando perguntas como:**
   - `oi`
   - `filmes`
   - `preço`
   - `horario`
   - `sair`

## Estrutura dos arquivos

- `servidor.py`: Código do chatbot (servidor).
- `cliente.py`: Código do cliente para interação.
- `README.md`: Este arquivo.

## Exemplo de uso

```
Conectado ao CineBot! (Digite 'sair' para encerrar)
----------------------------------------
Você: filmes
Bot: Hoje temos em cartaz: 1. Oppenheimer, 2. Barbie e 3. Homem-Aranha.
----------------------------------------
Você: preço
Bot: O ingresso custa R$ 30,00 (inteira) e R$ 15,00 (meia).
----------------------------------------
Você: sair
Bot: Obrigado por utilizar o CineBot. Até logo!
----------------------------------------
```

## Observações

- O projeto utiliza apenas recursos básicos de sockets, sem threads ou múltiplos clientes simultâneos.
- O foco é consolidar o aprendizado sobre comunicação em rede e manipulação de sockets em Python.

---

**Desenvolvido para o desafio acadêmico da Unisinos - Redes de Computadores.**