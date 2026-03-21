# wsBackend-Fabrica26.1

Nome: Isaque Lael de Sena Moreira

Aplicacao Django para gerenciamento de categorias e armazenamento de conselhos externos consumidos da API publica Advice Slip.

## Visao geral

O projeto permite:

- Cadastrar, editar, listar e excluir categorias.
- Buscar um conselho aleatorio em uma API externa.
- Salvar o conselho no banco de dados associado a uma categoria.
- Visualizar os conselhos dentro de cada categoria na interface web.

## Stack utilizada

- Python
- Django
- Requests (consumo HTTP da API externa)
- SQLite (banco padrao em desenvolvimento)
- Bootstrap 5 (templates HTML)

## Estrutura do projeto

```text
wsBackend-Fabrica26.1/
|-- Advice/
|   |-- manage.py
|   |-- Advice/
|   |   |-- settings.py
|   |   |-- urls.py
|   |   |-- asgi.py
|   |   |-- wsgi.py
|   |
|   |-- advice_app/
|       |-- models.py
|       |-- views.py
|       |-- forms.py
|       |-- urls.py
|       |-- migrations/
|       |-- templates/
|           |-- base.html
|           |-- categorias/
|           |-- advices/
|
|-- .gitignore
|-- README.md
```

## Modelagem principal

### Categoria

- `nome`
- `descricao`
- `cor_etiqueta`
- `criado_em`

### Advice

- `texto`
- `identificador_api`
- `categoria` (FK para Categoria)
- `data_importacao`

## Como executar localmente

### 1. Entrar na pasta do projeto Django

```bash
cd Advice
```

### 2. Criar e ativar ambiente virtual

Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

Como nao existe arquivo de dependencias versionado no repositorio, instale o minimo necessario:

```bash
pip install -r requirements.txt
```

### 4. Aplicar migracoes

```bash
python manage.py migrate
```

### 5. Rodar servidor

```bash
python manage.py runserver
```

Aplicacao disponivel em:

- `http://127.0.0.1:8000/`

## Rotas principais

- `GET /categorias/` lista categorias
- `GET/POST /categorias/nova/` cria categoria
- `GET/POST /categorias/editar/<id>/` edita categoria
- `GET/POST /categorias/deletar/<id>/` exclui categoria
- `GET/POST /conselho/novo/` busca conselho externo e salva no banco
- `GET /admin/` painel administrativo Django

## Consumo da API externa

O consumo e feito em `AdviceCreateFromExternalView`:

1. O usuario escolhe uma categoria no formulario.
2. O backend chama `https://api.adviceslip.com/advice`.
3. A resposta JSON retorna um objeto `slip` com `id` e `advice`.
4. O sistema preenche os campos do modelo `Advice` e salva no banco.

Exemplo de resposta da API:

```json
{
	"slip": {
		"id": 123,
		"advice": "Always backup your work."
	}
}
```

## Comandos uteis

Criar superusuario:

```bash
python manage.py createsuperuser
```

Gerar novas migracoes:

```bash
python manage.py makemigrations
python manage.py migrate
```
