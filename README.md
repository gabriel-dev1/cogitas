# Cogitas

Aplicação web feita em Python com o framework **Pyramid**. Usa **Jinja2** nos templates, **SQLAlchemy** e **Alembic** para o banco de dados (SQLite) e **Waitress** como servidor.

---

## 📋 Pré-requisitos

Instale antes de começar:

- **Python 3.8 ou mais recente** (o CI usa o **3.12**, que é o recomendado)
- **pip** e o módulo **venv**
- **Git**
- **make** (opcional, mas deixa os comandos mais curtos)

> No Ubuntu/Debian, se o `venv` não vier instalado:
> ```bash
> sudo apt install python3-venv python3-pip make
> ```

Para conferir as versões:

```bash
python3 --version
git --version
```

---

## 🚀 Passo a passo

### 1. Clone o repositório

```bash
git clone https://github.com/gabriel-dev1/cogitas.git
cd cogitas
```

> Rode todos os comandos abaixo na raiz do projeto, a pasta que tem o `pyproject.toml`.

### 2. Crie o ambiente virtual

```bash
python3 -m venv .venv
```

### 3. Ative o ambiente virtual

**Linux / macOS:**
```bash
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.venv\Scripts\activate.bat
```

### 4. Instale as dependências

```bash
pip install --upgrade pip
pip install -e ".[testing]"
```

O comando instala o projeto em modo editável, junto com as ferramentas de teste e lint (pytest, WebTest, ruff, pip-audit).

> Se não for rodar testes, `pip install -e .` já basta.

### 5. Crie o banco de dados

O projeto já vem com as migrações prontas em `cogitas/alembic/versions/`. Basta aplicá-las:

```bash
alembic -c development.ini upgrade head
```

Isso cria o arquivo `cogitas.sqlite` na raiz do projeto.

### 6. (Opcional) Insira os dados iniciais

```bash
initialize_cogitas_db development.ini
```

### 7. Inicie o servidor

```bash
pserve development.ini --reload
```

O `--reload` reinicia o servidor sozinho sempre que um arquivo do código muda.

### 8. Abra no navegador

Acesse **http://localhost:6543**

Rotas disponíveis:

| Rota      | Página  |
|-----------|---------|
| `/`       | Início  |
| `/conta`  | Conta   |
| `/criar`  | Criar   |
| `/pensar` | Pensar  |
| `/editar` | Editar  |

Para parar o servidor, use `Ctrl + C`.

---

## ⚡ Atalho com Makefile (Linux/macOS)

Com o `make` instalado, os passos 2 a 7 se resumem a:

```bash
make dev-install   # cria o .venv e instala as dependências
make migrate       # aplica as migrações do banco
make run           # sobe o servidor em http://localhost:6543
```

Nesse caso não é preciso ativar o ambiente virtual: o Makefile usa direto os executáveis de `.venv/bin/`.

Para ver todos os comandos:

```bash
make help
```

| Comando                       | O que faz                                    |
|-------------------------------|----------------------------------------------|
| `make venv`                   | Cria o ambiente virtual `.venv`              |
| `make install`                | Instala só as dependências da aplicação      |
| `make dev-install`            | Instala também as dependências de teste      |
| `make migrate`                | Aplica as migrações (`upgrade head`)         |
| `make revision m="mensagem"`  | Gera uma nova migração automática            |
| `make downgrade`              | Desfaz a última migração                     |
| `make run`                    | Servidor de desenvolvimento com auto-reload  |
| `make prod`                   | Servidor com `production.ini`                |
| `make routes`                 | Lista as rotas da aplicação                  |
| `make test`                   | Roda os testes                               |
| `make clean`                  | Apaga os caches                              |

---

## 🧪 Testes e qualidade de código

Com o ambiente virtual ativado:

```bash
pytest                 # roda os testes
ruff check .           # lint
ruff format --check .  # confere a formatação
pip-audit              # procura vulnerabilidades nas dependências
```

São as mesmas verificações que o GitHub Actions roda em cada Pull Request para a `main`.

---

## 🌐 Modo produção

```bash
pserve production.ini
```

> ⚠️ Em `production.ini` o servidor escuta em `*:6543`, ou seja, fica acessível para outras máquinas da rede. O banco também é o `cogitas.sqlite`, então rode antes `alembic -c production.ini upgrade head`.

---

## 🛠️ Problemas comuns

| Problema | Solução |
|----------|---------|
| `command not found: pserve` / `alembic` | O ambiente virtual não está ativado. Rode `source .venv/bin/activate`. |
| `no such table` ou `OperationalError` | O banco não foi criado. Rode `alembic -c development.ini upgrade head`. |
| `Address already in use` na porta 6543 | Outro processo está usando a porta. Encerre-o ou mude `listen` na seção `[server:main]` do `development.ini`. |
| `error: externally-managed-environment` | Você tentou instalar fora do venv. Crie e ative o `.venv` primeiro (passos 2 e 3). |
| O PowerShell bloqueia o `Activate.ps1` | Rode `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
| Mudanças no CSS não aparecem | Use `development.ini`: nele o cache dos arquivos estáticos fica desativado. |

---

## 📁 Estrutura do projeto

```
cogitas/
├── cogitas/
│   ├── alembic/          # migrações do banco
│   ├── models/           # modelos SQLAlchemy
│   ├── scripts/          # script de dados iniciais
│   ├── static/           # CSS, JS e imagens
│   ├── templates/        # templates Jinja2
│   ├── views/            # views (controllers)
│   └── routes.py         # definição das rotas
├── tests/                # testes
├── development.ini       # configuração de desenvolvimento
├── production.ini        # configuração de produção
├── testing.ini           # configuração de testes
├── Makefile
└── pyproject.toml        # dependências e metadados
```
  ```
