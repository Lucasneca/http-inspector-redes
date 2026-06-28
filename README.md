# HTTP Inspector: Mini Servidor Web para Visualização de Requisições HTTP

## Breve descrição do projeto

O HTTP Inspector é um laboratório didático desenvolvido para a disciplina de Redes de Computadores. O projeto consiste em um mini servidor web feito em Python, utilizando a biblioteca socket, com o objetivo de demonstrar de forma prática como ocorre a comunicação entre um cliente e um servidor por meio do protocolo HTTP.

Ao acessar o servidor pelo navegador, o usuário pode visualizar páginas HTML, enviar dados por um formulário e acompanhar, em um dashboard, as requisições recebidas pelo servidor. O sistema exibe informações como método HTTP utilizado, rota acessada, cabeçalhos da requisição, dados enviados pelo formulário e endereço do cliente.

## Conteúdos de redes explorados

O projeto aborda os seguintes conteúdos da disciplina:

- Comunicação cliente-servidor.
- Utilização de soquetes TCP.
- Protocolo HTTP.
- Requisições e respostas HTTP.
- Métodos GET e POST.
- Cabeçalhos HTTP.
- Envio de dados por formulário HTML.
- Utilização de threads para atender múltiplas conexões.
- Dashboard para visualização dinâmica das requisições.

## Objetivo

O objetivo do projeto é desenvolver um mini servidor web simples, capaz de receber requisições HTTP de um navegador e retornar uma resposta em HTML.

Além disso, o projeto mostra informações básicas da requisição, como:

- Método utilizado, por exemplo GET ou POST.
- Rota acessada, por exemplo `/`, `/sobre`, `/submit` ou `/dashboard`.
- Cabeçalhos enviados pelo navegador.
- Dados enviados pelo usuário em um formulário.
- Endereço do cliente que realizou a requisição.

## Estratégia de implementação

A implementação foi feita em Python, utilizando principalmente a biblioteca socket, responsável pela comunicação entre cliente e servidor.

O servidor cria um socket TCP, associa esse socket ao endereço 127.0.0.1 e à porta 8080, e fica aguardando conexões de clientes. Quando o navegador acessa o endereço do servidor, uma requisição HTTP é enviada. O servidor recebe essa requisição, interpreta as informações principais e retorna uma resposta HTTP contendo uma página HTML.

Também foi utilizada a biblioteca threading, permitindo que cada conexão seja tratada em uma thread separada. Dessa forma, o servidor consegue atender mais de uma requisição sem bloquear completamente o funcionamento da aplicação.

## Pré-requisitos

Para executar o projeto, é necessário ter instalado:

- Python 3.8 ou superior.
- Navegador web, como Google Chrome, Microsoft Edge, Firefox ou similar.
- Git, caso o projeto seja clonado de um repositório.

Não é necessário instalar bibliotecas externas.

## Instruções de instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/Lucasneca/http-inspector-redes.git
```

### 2. Entrar na pasta do projeto

```bash
cd http-inspector-redes
```

### 3. Executar o servidor

```bash
python server.py
```

### 4. Acessar pelo navegador

Depois de iniciar o servidor, acesse:

http://127.0.0.1:8080/

## Rotas disponíveis

| Rota | Método | Descrição |
|---|---|---|
| `/` | GET | Página inicial com formulário de teste. |
| `/sobre` | GET | Página explicando o objetivo do projeto. |
| `/submit` | POST | Recebe os dados enviados pelo formulário. |
| `/dashboard` | GET | Exibe o dashboard com as requisições recebidas. |
| `/api/requests` | GET | Retorna em JSON o histórico das últimas requisições. |

## Como testar

1. Execute o arquivo `server.py`.
2. Abra o navegador no endereço `http://127.0.0.1:8080/`.
3. Preencha o formulário com nome e mensagem.
4. Envie o formulário.
5. Acesse `http://127.0.0.1:8080/dashboard`.
6. Observe as informações registradas, como método, rota, cabeçalhos e dados enviados.
7. Teste também a rota `http://127.0.0.1:8080/sobre?disciplina=redes` para visualizar a captura da rota acessada com parâmetro.

## Autoria e contribuições

- Lucas Caseli Rodrigues Neca: participação na definição do tema, desenvolvimento do servidor em Python, implementação do tratamento de requisições HTTP, criação do dashboard e organização da documentação.
- Mateus Floria Baumgaertner: participação na definição do tema, apoio na estruturação da apresentação, testes da aplicação, revisão da documentação e contribuição na demonstração do funcionamento do projeto.


