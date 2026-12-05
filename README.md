# Exercício 4.2 — MCP para a API de tarefas

Este projeto expõe duas ferramentas MCP que usam a API REST criada no exercício 4.1:

- `criar_tarefa(titulo)` cria uma tarefa.
- `listar_tarefas()` lista as tarefas.

## Preparação

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Mantenha a API do exercício 4.1 rodando em `http://localhost:8000` em outro terminal.

## Executar o cliente de teste

```bash
python cliente_teste.py
```

O cliente inicia `servidor_mcp.py` via transporte stdio, lista as ferramentas, cria uma tarefa e lista as tarefas pela API. A saída é um envelope JSON com `tools`, `criar_resultado` e `listar_resultado`.

## Reflexão

O MCP esconde detalhes HTTP, como método, rota e formato da requisição. Quem chama a ferramenta só precisa conhecer `criar_tarefa(titulo)` ou `listar_tarefas()`.
