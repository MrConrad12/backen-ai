from fastapi import APIRouter, HTTPException
from app.db.database import SupabaseService
from app.models.todo import TodoCreate, TodoResponse

router = APIRouter()
supabase = SupabaseService()

@router.post("/", response_model=TodoResponse)
def create_user(user: TodoCreate):
    new_user = supabase.insert("TodoList", user.dict())
    if not new_user:
        raise HTTPException(status_code=400, detail="Impossible de créer l'utilisateur.")
    return new_user[0]

@router.get("/{todo_id}", response_model=TodoResponse)
def get_user(todo_id: int):
    user = supabase.fetch_by_id("TodoList", todo_id)
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé.")
    return user[0]
