from enum import IntEnum  
from typing import List,Optional

from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field

api = FastAPI()

class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1

class TodoBase(BaseModel):
    todo_name: str = Field(..., min_length=3, max_length=512, description='Name of todo')
    description:str = Field(..., description="Description of the todo")
    priority: Priority = Field(default=Priority.LOW, description="Priority of the todo")

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    todo_id:int = Field(...,description="Unique identifier of the todo")

class TodoUpdate(BaseModel):
    todo_name: Optional[str] = Field(None, min_length=3, max_length=512, description='Name of todo')
    description:Optional[str] = Field(None, description="Description of the todo")
    priority: Optional[Priority] = Field(None, description="Priority of the todo")


all_todos = [
    Todo(todo_id = 1, todo_name ="Sports", description= "Go to the gym", priority=Priority.MEDIUM),
    Todo(todo_id = 2, todo_name ="Read", description= "Read 10 pages", priority=Priority.HIGH),
    Todo(todo_id = 3, todo_name ="Shop", description= "Go Shopping", priority=Priority.MEDIUM),
    Todo(todo_id = 4, todo_name ="Study", description= "Study for exam", priority=Priority.LOW),
    Todo(todo_id = 5, todo_name ="Meditate", description= "Meditate 20 mins", priority=Priority.HIGH),
]

# get a single todo
@api.get('/todo/{todo_id}', response_model=Todo)
def get_todo(todo_id:int):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            return todo 
    raise HTTPException(status_code=404, detail='Todo not found')

# get all todos or first n todos
@api.get("/todos",response_model=List[Todo])
def get_todos(first_n:int = None):
    if first_n:
        return all_todos[:first_n]
    else:
        return all_todos  

# add a todo without pydantic
@api.post("/todos", response_model=Todo)
def create_todo(todo:TodoCreate):
    new_todo_id = max(todo.todo_id for todo in all_todos) + 1
    new_todo = Todo(todo_id = new_todo_id, todo_name = todo.todo_name, description = todo.description, priority=todo.priority )
    all_todos.append(new_todo)
    return new_todo

#update a todo without pydantic
@api.put('/todo/update/{todo_id}', response_model=Todo)
def update_todo(todo_id:int, updated_todo: TodoUpdate):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            if updated_todo.todo_name is not None:
                todo.todo_name = updated_todo.todo_name
            if updated_todo.description is not None:
                todo.description = updated_todo.description
            if updated_todo.priority is not None:
                todo.priority = updated_todo.priority
            return todo
    raise HTTPException(status_code=404, detail='Todo not found')

#delete a todo without pydantic
@api.delete("/todos/{todo_id}", response_model=Todo)
def delete_todo(todo_id:int):
    for index,todo in enumerate(all_todos):
        if todo.todo_id == todo_id:
            deleted_todo = all_todos.pop(index)
            return deleted_todo
    raise HTTPException(status_code=404, detail='Todo not found')