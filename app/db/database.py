from supabase import create_client, Client
from app.core.config import Settings

class SupabaseService:
    def __init__(self):
        self.supabase: Client = create_client(Settings.SUPABASE_URL, Settings.SUPABASE_KEY)

    def insert(self, table: str, data: dict):
        response = self.supabase.table(table).insert(data).execute()
        return response.data

    def fetch_all(self, table: str):
        response = self.supabase.table(table).select("*").execute()
        return response.data

    def fetch_by_id(self, table: str, id_value: int, id_column: str = "id"):
        response = self.supabase.table(table).select("*").eq(id_column, id_value).execute()
        return response.data

    def update(self, table: str, id_value: int, update_data: dict, id_column: str = "id"):
        response = self.supabase.table(table).update(update_data).eq(id_column, id_value).execute()
        return response.data

    def delete(self, table: str, id_value: int, id_column: str = "id"):
        response = self.supabase.table(table).delete().eq(id_column, id_value).execute()
        return response.data
