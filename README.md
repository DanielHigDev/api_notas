# Notes system with CRUD
This is a project which you can use to set up your different tasks that you have.

## How to run this project?

1. First: you need to pass to the directory called "api_notas"
``` 
cd .\api_notas\
```
2. Second: create a new virtual enviroment 
``` 
python -m venv .venv
```
3. third: after creating the virtual enviroment, we need to activate it:
``` 
.venv/Scripts/activate
```
4. fourth: when we activate the enviroment. We install the requirements
``` 
pip install -r requirements.txt
```
5. fifth: Finally, you'll active the server locally on your computer
``` 
fastapi dev main.py
```
## Endpoints
We have 5 endpoints:
1. GET /tareas: It gives us the information
2. GET /tareas/1: We use it to see a specific information with its id
3. POST /tareas: We use it to create a new task
4. PUT /tareas/1: We use it when we want to update a task
5. DELETE /tareas/1: We use it to delete a task 