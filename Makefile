VENV = .venv
BIN = $(VENV)/bin
PYTHON = $(BIN)/python
PIP = $(BIN)/pip
PSERVE = $(BIN)/pserve
ALEMBIC = $(BIN)/alembic

# Arquivos de configuração (.ini)
DEV_INI = development.ini
TEST_INI = testing.ini
PROD_INI = production.ini

.PHONY: help venv install dev-install migrate revision downgrade init-db run prod routes test clean

help: ## Mostra os comandos disponíveis
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

venv: ## Cria o ambiente virtual
	python3 -m venv $(VENV)

install: venv ## Instala o pacote Pyramid em modo editável
	$(PIP) install --upgrade pip
	$(PIP) install -e .

dev-install: venv ## Instala dependências de desenvolvimento e testes
	$(PIP) install --upgrade pip
	$(PIP) install -e ".[testing]"

# --- Banco de Dados & Alembic ---

migrate: ## Aplica todas as migrações pendentes no banco (upgrade head)
	$(ALEMBIC) -c $(DEV_INI) upgrade head

revision: ## Cria nova migração autogenerate (ex: make revision m="cria tabela usuarios")
	$(ALEMBIC) -c $(DEV_INI) revision --autogenerate -m "$(m)"

downgrade: ## Desfaz a última migração aplicada
	$(ALEMBIC) -c $(DEV_INI) downgrade -1

init-db: migrate ## Popula dados iniciais (se houver script initialize_db)
	$(BIN)/initialize_cogitas_db $(DEV_INI)

# --- Execução & Inspeção ---

run: ## Sobe o servidor de desenvolvimento com auto-reload
	$(PSERVE) $(DEV_INI) --reload

prod: ## Sobe o servidor usando configuração de produção
	$(PSERVE) $(PROD_INI)

routes: ## Lista todas as rotas registradas na aplicação
	$(BIN)/proutes $(DEV_INI)

# --- Testes & Limpeza ---

test: ## Roda os testes com pytest usando testing.ini
	$(BIN)/pytest -c $(TEST_INI)

clean: ## Remove caches temporários
	rm -rf __pycache__ .pytest_cache *.egg-info
