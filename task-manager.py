#!/usr/bin/env python3

import json
from datetime import datetime
from pathlib import Path
import os
import argparse

class TaskNotFoundException(Exception):
    def __init__(self, *args, num_task, met_name):
        super().__init__(*args)
        self.num_task = num_task
        self.met_name = met_name

    def __str__(self):
        return f'A Task {self.num_task} não foi encontrada para a função {self.met_name}'
    
class Task:
    def __init__(self, id, description, status="ToDo"):

        self.id = id
        self.description = description
        self.status = status
        self.createdAt = str(datetime.now().date())
        self.updatedAt = None
        self.deletedAt = None

    def toJson(self):
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "deletedAt": self.deletedAt
        }


class TaskManager:

    FILE_PATH = Path("task_manager.json")
    
    def __init__(self):
        
        self.data: dict = None
        
        try:
            self.isEmpty = True if os.path.getsize(self.FILE_PATH) <= 2 else False
            with open(
                self.FILE_PATH, "w+" if not self.data and self.isEmpty else "r"
            ) as file:

                if not self.isEmpty:
                    self.data = json.load(file)
                    print(f"Lendo Arquivo")
                else:
                    json.dump({"tasks": []}, file)
                    self.data = dict({"tasks": []})
                    print("Criando Arquivo!")
        
        except FileNotFoundError as fileError:
            with open(self.FILE_PATH, "w+") as file:

                json.dump({"tasks": []}, file)
                self.data = dict({"tasks": []})
                print("Criando Arquivo!")

    def addTask(self, description, status="ToDo"):
        id = 0

        if not self.data["tasks"]:
            self.data["tasks"].append(Task(id, description, status).toJson())
        else:
            self.data["tasks"].append(
                Task(
                    id=max(item["id"] for item in self.data["tasks"]) + 1,
                    description=description,
                    status=status,
                ).toJson()
            )

        with open(self.FILE_PATH, "w") as file:
            json.dump(self.data, file)

    def updateTask(self, id, description):
        
        if not self._findTask(id):
            return
        
        updateData = {
            "description": description,
            "updatedAt": str(datetime.now().date()) 
            }
        
        self.data['tasks'][id].update(updateData)
        
        with open(self.FILE_PATH, "w") as file:
            json.dump(self.data, file)

    def deleteTask(self, id):
        
        if not self._findTask(id):
            return False
        
        for task in self.data['tasks']:
            if task['id'] == id and not task['deletedAt']:
                task['deletedAt'] = str(datetime.now())  
                break
        

        with open(self.FILE_PATH, "w") as file:
            json.dump(self.data, file)
        
    def _findTask(self, id):

        
        if id >= len(self.data['tasks']) or id < 0:
            raise TaskNotFoundException(num_task=id, met_name=self._findTask.__name__)
        
        elif self.data['tasks'][id]['deletedAt']:
            raise TaskNotFoundException(num_task=id, met_name=self._findTask.__name__)
        
        return self.data['tasks'][id]
    
    def list(self, status = None):

        if not self.data:
            return 
        
        print(f'{'ID':>5} {'Status':^13} {'Description':<20} {'Created At':<15}')
        for task in self.data['tasks']:

            string = f'{task['id']:>5} {task['status']:^13} {task['description']:<20} {task['createdAt']:<20}'

            if not task['deletedAt'] and not status:
                print(string)

            elif not task['deletedAt'] and status in task['status']:
                print(string)


    def markAs(self, id,  status = 'ToDo'):

        task = self._findTask(id)
        
        if not task: 
            return
                
        updateData = {
            "status": status,
            "updatedAt": str(datetime.now().date()) 
        }

        self.data['tasks'][id].update(updateData)

        with open(self.FILE_PATH, 'w') as file:
            json.dump(self.data, file)


def main():    
    taskManager = TaskManager()

    parser = argparse.ArgumentParser(
        prog='task-manager',
        description='Programa CLI para criação, edição e exclusão de tarefas'
    )

    parser.add_argument('command', help='Utilize os comandos padrão para modificar tasks', choices=['list', 'add', 'update', 'delete', 'mark-in-progress', 'mark-done'], default='show-tasks')
    parser.add_argument('action', nargs='*', help='Pode ser o número da task, talvez o valor de nome, etc')

    args = parser.parse_args()

    args_len = len(args.action)
    if args_len > 3:
        print('Valor muito alto de argumentos')
        return 
    
    try:
        match args.command:
            case 'list':
                choices = {'todo': 'ToDo', 'done':'Done', 'in-progress':'In Progress'}

                if args_len == 0:
                    taskManager.list()
                elif args_len == 1:
                    if args.action[0] in choices:
                        taskManager.list(choices[args.action[0]])
                    else:
                        print('Status não encontrado')
                else:
                    return
                    
            
            case 'add':
                taskManager.addTask(args.action[0]) if args_len == 1 else print('Argumentos demais')
            
            case 'update':
                taskManager.updateTask(int(args.action[0]), args.action[1]) if args_len == 2 else print('Argumentos demais')

            case 'delete':
                taskManager.deleteTask(int(args.action[0])) if args_len == 1 else print('Argumentos demais')

            case 'mark-in-progress':
                taskManager.markAs(int(args.action[0]), 'In Progress')

            case 'mark-done':
                taskManager.markAs(int(args.action[0]), 'Done')

            case _:
                return 
    except TaskNotFoundException as taskNotFound:
        print(taskNotFound)

if __name__ == '__main__':


    main()