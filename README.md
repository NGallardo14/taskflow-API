# Bienvenid@ a TaskFlow API

TaskFlow API es una API REST para la gestión de tareas. 

---

## 💻 Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python | Lenguaje principal |
| FastAPI | Framework Backend |
| SQLite | Base de datos |
| SQLAlchemy | ORM |
| Pydantic | Validación y serialización de datos |
| uv | Gestión de dependencias y entornos virtuales |
| Git | Gestión de versiones |

## ✨Endpoints
| Método | Endpoint | Uso | Estado |
|---|---|---|---|
| GET | /tasks | Obtiene todas las tareas | DESARROLLADO |
| POST | /tasks | Crea una tarea nueva | DESARROLLADO |
| GET | /task/{id} | Obtiene una tarea por su ID | DESARROLLADO |
| PUT | /task/{id} | Actualiza una tarea por su ID | DESARROLLADO | 
| PATCH | /task/{id} | Actualiza parcialmente una tarea por su ID | DESARROLLADO |
| DELETE | /task/{id} | Elimmina una tarea por su ID | DESARROLLADO |
| PATCH | /task/{id}/status | Actualiza el status de una tarea por su ID | DESARROLLADO |

## 📝 ATRIBUTOS DE TAREA 
| CAMPO | TIPO | DESCRIPCIÓN | 
|---|---|---|
| id | Integer | Identificador único autoincrementado |
| name | String | Nombre de la tarea | 
| description | String | Descripción de la tarea | 
| status | Enum | Estado actual de la tarea |
| created_at | Datetime | Fecha y hora de creación de la tarea | 
| due_date | Datetime | Fecha y hora de vencimiento de la tarea | 

### Estados disponibles

🟡 CREATED | Creada
🟣 IN_PROGRESS | En curso
🟠 PAUSED | En pausa
🟢 COMPLETED | Finalizada

## ⚙️ Instalación y ejecución
#### 1. Clonar repositorio
```bash
git clone https://github.com/NGallardo14/taskflow-API.git
```

#### 2.Acceder al proyecto
```bash
cd taskflow-API
```

#### 3. Instalar dependencias
```bash
uv sync
```

#### 4. Iniciar
```bash
uv run fastapi dev
```
> **ACCEDE EN:** http://127.0.0.1:8000

## 👨‍💻 Autor

### Nicolás
