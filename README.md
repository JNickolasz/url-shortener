# Django URL Shortener (Encurtador de URLs) 🚀

Este é um MVP de uma API robusta de encurtamento de URLs desenvolvida com **Django** e **SQLite**. A API utiliza codificação em **Base62** para gerar códigos curtos e exclusivos e conta com suporte nativo para geração de **QR Codes** em formato Base64.

---

## 🛠️ Tecnologias e Dependências

- **Python 3.12+**
- **Django 6.0.x**
- **pybase62** — Para conversão e codificação numérica de IDs na Base62.
- **qrcode** — Para geração do QR Code associado ao link encurtado.

---

## 🚀 Instalação e Execução

### 1. Clonar o projeto e acessar a pasta correspondente
```bash
cd url-shortener
```

### 2. Ativar o ambiente virtual (`virtualenv`)
Se o ambiente virtual ainda não estiver configurado ou ativado, você pode ativá-lo com:
```bash
source .venv/bin/activate
```

### 3. Instalar as dependências
Acesse o diretório do servidor e instale os pacotes necessários:
```bash
cd server
pip install -r requirements.txt
```

### 4. Executar as Migrações
Certifique-se de migrar o banco de dados antes de iniciar o servidor:
```bash
python manage.py migrate
```

### 5. Iniciar o Servidor de Desenvolvimento
```bash
python manage.py runserver
```
O servidor estará rodando em `http://127.0.0.1:8000/`.

---

## 📌 Documentação da API

Abaixo estão os endpoints disponíveis na API:

### 1. Encurtar URL
Gera um código curto exclusivo em Base62 para a URL fornecida e cria um QR Code em formato Base64.

* **Rota:** `/shortener/`
* **Método:** `POST`
* **Headers:** `Content-Type: application/json`
* **Corpo da Requisição (JSON):**
```json
{
  "original_url": "https://www.google.com"
}
```

* **Exemplo de Resposta de Sucesso (`201 Created`):**
```json
{
  "original_url": "https://www.google.com",
  "shortened_url": "1A",
  "qrcode": "iVBORw0KGgoAAAANSUhEUgAAAJQAAACUCAYAAAB...",
  "message": "url encurtada com sucesso!"
}
```

* **Respostas de Erro:**
  - `400 Bad Request` — URL inválida ou ausente:
  ```json
  {
    "error": "original_url é obrigatório!"
  }
  ```
  ou
  ```json
  {
    "error": "original_url inválida"
  }
  ```

---

### 2. Redirecionar URL
Busca a URL original associada ao código encurtado e redireciona o usuário (redirecionamento HTTP 302).

* **Rota:** `/<str:shortened_url>/`
* **Método:** `GET`
* **Exemplo:** `http://127.0.0.1:8000/1A/`

> [!NOTE]
> Se o código fornecido não for encontrado, a API responderá com uma página padrão HTTP 404.

---

### 3. Decodificar URL (Detalhes)
Retorna as informações decodificadas de uma URL curta sem realizar o redirecionamento.

* **Rota:** `/decode/<str:shortened_url>/`
* **Método:** `GET`
* **Exemplo:** `http://127.0.0.1:8000/decode/1A/`

* **Exemplo de Resposta de Sucesso (`200 OK`):**
```json
{
  "decoded_id": 102,
  "original_url": "https://www.google.com",
  "shortened_url": "1A",
  "message": "id descriptografada com sucesso!"
}
```

---

## 🗂️ Estrutura de Pastas (Principais arquivos)

```text
server/
├── manage.py
├── requirements.txt
├── url_shortener/          # Configurações globais do projeto Django
│   ├── urls.py
│   └── settings.py
└── shortener/              # Aplicação do Encurtador
    ├── models.py           # Definição do modelo UrlModel
    ├── views.py            # Regras de negócio e endpoints HTTP
    ├── utils.py            # Codificação Base62, QRCode e Validação de URL
    └── urls.py             # Rotas internas do app
```
