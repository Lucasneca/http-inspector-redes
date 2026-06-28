import socket
import threading
import json
from datetime import datetime
from urllib.parse import parse_qs, urlparse
from html import escape

HOST = "127.0.0.1"
PORT = 8080

request_logs = []
logs_lock = threading.Lock()
MAX_LOGS = 50


def html_page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{escape(title)}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 0;
            background: #f4f6f8;
            color: #222;
        }}
        header {{
            background: #1f2937;
            color: white;
            padding: 20px 32px;
        }}
        main {{
            max-width: 1000px;
            margin: 24px auto;
            background: white;
            padding: 24px;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        }}
        a {{ color: #2563eb; text-decoration: none; font-weight: bold; }}
        a:hover {{ text-decoration: underline; }}
        input, textarea {{
            width: 100%;
            padding: 10px;
            margin: 8px 0 16px;
            border: 1px solid #ccc;
            border-radius: 8px;
            font-size: 15px;
        }}
        button {{
            background: #2563eb;
            color: white;
            border: none;
            padding: 12px 18px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 15px;
        }}
        button:hover {{ background: #1d4ed8; }}
        .card {{
            border: 1px solid #e5e7eb;
            border-radius: 10px;
            padding: 16px;
            margin-bottom: 16px;
            background: #fafafa;
        }}
        code, pre {{
            background: #111827;
            color: #d1d5db;
            padding: 12px;
            border-radius: 8px;
            display: block;
            white-space: pre-wrap;
            overflow-x: auto;
        }}
        .method {{
            display: inline-block;
            padding: 4px 8px;
            border-radius: 6px;
            background: #dbeafe;
            color: #1e40af;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <header>
        <h1>{escape(title)}</h1>
        <p>Mini servidor web didático para visualizar requisições HTTP usando sockets em Python.</p>
    </header>
    <main>
        {body}
    </main>
</body>
</html>"""


def build_response(body: str, status: str = "200 OK", content_type: str = "text/html; charset=utf-8") -> bytes:
    encoded_body = body.encode("utf-8")
    response = (
        f"HTTP/1.1 {status}\r\n"
        f"Content-Type: {content_type}\r\n"
        f"Content-Length: {len(encoded_body)}\r\n"
        f"Connection: close\r\n"
        f"\r\n"
    ).encode("utf-8") + encoded_body
    return response


def parse_http_request(raw_request: bytes):
    text = raw_request.decode("utf-8", errors="replace")
    header_part, _, body = text.partition("\r\n\r\n")
    lines = header_part.split("\r\n")

    if not lines or len(lines[0].split()) < 3:
        return None

    method, target, http_version = lines[0].split(maxsplit=2)
    headers = {}
    for line in lines[1:]:
        if ":" in line:
            key, value = line.split(":", 1)
            headers[key.strip()] = value.strip()

    parsed_url = urlparse(target)
    query_params = parse_qs(parsed_url.query)
    form_data = {}

    content_type = headers.get("Content-Type", "")
    if method.upper() == "POST" and "application/x-www-form-urlencoded" in content_type:
        form_data = parse_qs(body)

    return {
        "method": method,
        "target": target,
        "path": parsed_url.path,
        "query": query_params,
        "http_version": http_version,
        "headers": headers,
        "body": body,
        "form_data": form_data,
        "raw": text,
    }


def add_log(client_address, request_data):
    log = {
        "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "client": f"{client_address[0]}:{client_address[1]}",
        "method": request_data["method"],
        "path": request_data["path"],
        "target": request_data["target"],
        "http_version": request_data["http_version"],
        "headers": request_data["headers"],
        "body": request_data["body"],
        "form_data": request_data["form_data"],
    }
    with logs_lock:
        request_logs.insert(0, log)
        del request_logs[MAX_LOGS:]


def home_page():
    body = """
    <h2>Teste de requisições HTTP</h2>
    <p>Esta página permite enviar dados para o servidor usando o método <strong>POST</strong>.</p>

    <div class="card">
        <h3>Formulário de teste</h3>
        <form action="/submit" method="POST">
            <label>Nome:</label>
            <input type="text" name="nome" placeholder="Digite seu nome" required>

            <label>Mensagem:</label>
            <textarea name="mensagem" placeholder="Digite uma mensagem" required></textarea>

            <button type="submit">Enviar para o servidor</button>
        </form>
    </div>

    <div class="card">
        <h3>Rotas disponíveis</h3>
        <p><a href="/dashboard">Abrir dashboard de requisições</a></p>
        <p><a href="/sobre">Ver página sobre o projeto</a></p>
    </div>

    <h3>Como testar pelo navegador</h3>
    <pre>http://127.0.0.1:8080/
http://127.0.0.1:8080/sobre?disciplina=redes</pre>
    """
    return html_page("HTTP Inspector", body)


def about_page():
    body = """
    <h2>Sobre o projeto</h2>
    <p>O HTTP Inspector é um laboratório didático feito pelos alunos Lucas Caseli Rodrigues Neca e Mateus Floria Baumgaertner da disciplina de Redes de Computadores.</p>
    <p>Ele demonstra, de forma simples, como um navegador envia uma requisição HTTP para um servidor e como o servidor interpreta essas informações para gerar uma resposta.</p>

    <div class="card">
        <h3>Conteúdos de redes explorados</h3>
        <ul>
            <li>Comunicação cliente-servidor.</li>
            <li>Utilização de sockets TCP.</li>
            <li>Requisições e respostas HTTP.</li>
            <li>Métodos GET e POST.</li>
            <li>Cabeçalhos HTTP.</li>
            <li>Uso de threads para atender múltiplas conexões.</li>
            <li>Dashboard com atualização dinâmica.</li>
        </ul>
    </div>

    <p><a href="/">Voltar para a página inicial</a></p>
    """
    return html_page("Sobre o HTTP Inspector", body)


def dashboard_page():
    body = """
    <h2>Dashboard em tempo real</h2>
    <p>Esta tela consulta a rota <strong>/api/requests</strong> a cada 1 segundo e mostra as últimas requisições recebidas pelo servidor.</p>
    <p><a href="/">Voltar para a página inicial</a></p>
    <div id="requests"></div>

    <script>
        async function carregarRequisicoes() {
            const resposta = await fetch('/api/requests');
            const dados = await resposta.json();
            const div = document.getElementById('requests');

            if (dados.length === 0) {
                div.innerHTML = '<p>Nenhuma requisição registrada ainda.</p>';
                return;
            }

            div.innerHTML = dados.map(req => `
                <div class="card">
                    <p><span class="method">${req.method}</span> <strong>${req.target}</strong></p>
                    <p><strong>Horário:</strong> ${req.timestamp}</p>
                    <p><strong>Cliente:</strong> ${req.client}</p>
                    <p><strong>Versão HTTP:</strong> ${req.http_version}</p>
                    <p><strong>Dados do formulário:</strong></p>
                    <pre>${JSON.stringify(req.form_data, null, 2)}</pre>
                    <p><strong>Cabeçalhos:</strong></p>
                    <pre>${JSON.stringify(req.headers, null, 2)}</pre>
                </div>
            `).join('');
        }

        carregarRequisicoes();
        setInterval(carregarRequisicoes, 1000);
    </script>
    """
    return html_page("Dashboard - HTTP Inspector", body)


def submit_page(request_data):
    form_data = request_data.get("form_data", {})
    nome = form_data.get("nome", [""])[0]
    mensagem = form_data.get("mensagem", [""])[0]

    body = f"""
    <h2>Dados recebidos pelo servidor</h2>
    <div class="card">
        <p><strong>Método utilizado:</strong> {escape(request_data['method'])}</p>
        <p><strong>Rota acessada:</strong> {escape(request_data['path'])}</p>
        <p><strong>Nome enviado:</strong> {escape(nome)}</p>
        <p><strong>Mensagem enviada:</strong> {escape(mensagem)}</p>
    </div>

    <h3>Corpo bruto da requisição</h3>
    <pre>{escape(request_data.get('body', ''))}</pre>

    <p><a href="/">Enviar outra mensagem</a></p>
    <p><a href="/dashboard">Ver no dashboard</a></p>
    """
    return html_page("Requisição recebida", body)


def not_found_page(path):
    body = f"""
    <h2>404 - Página não encontrada</h2>
    <p>A rota <strong>{escape(path)}</strong> não existe neste servidor.</p>
    <p><a href="/">Voltar para a página inicial</a></p>
    """
    return html_page("404 - Não encontrado", body)


def route_request(request_data):
    method = request_data["method"].upper()
    path = request_data["path"]

    if method == "GET" and path == "/":
        return build_response(home_page())
    if method == "GET" and path == "/sobre":
        return build_response(about_page())
    if method == "GET" and path == "/dashboard":
        return build_response(dashboard_page())
    if method == "GET" and path == "/api/requests":
        with logs_lock:
            data = json.dumps(request_logs, ensure_ascii=False, indent=2)
        return build_response(data, content_type="application/json; charset=utf-8")
    if method == "POST" and path == "/submit":
        return build_response(submit_page(request_data))

    return build_response(not_found_page(path), status="404 Not Found")


def receive_full_request(client_socket):
    raw_request = b""
    client_socket.settimeout(2)

    while b"\r\n\r\n" not in raw_request:
        chunk = client_socket.recv(4096)
        if not chunk:
            break
        raw_request += chunk

    header_text = raw_request.decode("utf-8", errors="replace")
    headers_part, _, current_body = header_text.partition("\r\n\r\n")

    content_length = 0
    for line in headers_part.split("\r\n"):
        if line.lower().startswith("content-length:"):
            try:
                content_length = int(line.split(":", 1)[1].strip())
            except ValueError:
                content_length = 0

    already_received = len(current_body.encode("utf-8"))
    while already_received < content_length:
        chunk = client_socket.recv(4096)
        if not chunk:
            break
        raw_request += chunk
        already_received += len(chunk)

    return raw_request


def handle_client(client_socket, client_address):
    try:
        raw_request = receive_full_request(client_socket)
        if not raw_request:
            return

        request_data = parse_http_request(raw_request)
        if request_data is None:
            response = build_response("Requisição inválida", status="400 Bad Request", content_type="text/plain; charset=utf-8")
        else:
            add_log(client_address, request_data)
            print(f"[{datetime.now().strftime('%H:%M:%S')}] {client_address[0]}:{client_address[1]} -> {request_data['method']} {request_data['target']}")
            response = route_request(request_data)

        client_socket.sendall(response)
    except Exception as error:
        error_message = f"Erro interno no servidor: {error}"
        client_socket.sendall(build_response(error_message, status="500 Internal Server Error", content_type="text/plain; charset=utf-8"))
    finally:
        client_socket.close()


def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print("Servidor HTTP Inspector iniciado.")
    print(f"Acesse: http://{HOST}:{PORT}")
    print("Pressione Ctrl+C para encerrar.\n")

    try:
        while True:
            client_socket, client_address = server_socket.accept()
            thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
            thread.daemon = True
            thread.start()
    except KeyboardInterrupt:
        print("\nServidor encerrado pelo usuário.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    start_server()
