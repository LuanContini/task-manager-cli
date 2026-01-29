# Task Manager

Uma aplicação CLI (Command Line Interface) para gerenciamento de tarefas com persistência em JSON.

## Funcionalidades

- **Listar tarefas** - Exibe todas as tarefas ou filtra por status
- **Adicionar tarefas** - Cria uma nova tarefa
- **Atualizar tarefas** - Modifica a descrição de uma tarefa
- **Deletar tarefas** - Marca tarefas como deletadas (soft delete)
- **Marcar progresso** - Altera o status para "In Progress" ou "Done"

## Instalação

### Execução Direta

```bash
python3 task-manager.py
```

### Instalação no PATH (Linux/macOS)

1. Torne o script executável:

```bash
chmod +x task-manager.py
```

2. Adicione o shebang no início do arquivo `task-manager.py`:

```python
#!/usr/bin/env python3
```

3. Copie para um diretório no PATH:

```bash
sudo cp task-manager.py /usr/local/bin/task-manager
```

4. Use sem prefixo `python3`:

```bash
task-manager list
```

```bash
python3 task-manager.py
```

## Uso

```bash
# Listar todas as tarefas
python3 task-manager.py list

# Listar por status (todo, in-progress, done)
python3 task-manager.py list todo

# Adicionar tarefa
python3 task-manager.py add "Descrição da tarefa"

# Atualizar tarefa
python3 task-manager.py update <id> "Nova descrição"

# Deletar tarefa
python3 task-manager.py delete <id>

# Marcar como em progresso
python3 task-manager.py mark-in-progress <id>

# Marcar como concluída
python3 task-manager.py mark-done <id>
```

## Estrutura

- `task-manager.py` - Código principal da aplicação
- `task_manager.json` - Armazenamento de dados das tarefas
