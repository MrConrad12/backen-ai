from environs import Env

env = Env()
env.read_env()  
class Settings:
    SUPABASE_URL: str = env("SUPABASE_URL")
    SUPABASE_KEY: str = env("SUPABASE_KEY")

    OPENAI_KEY: str = env.str("OPENAI_KEY")
    HUGGINGFACE_KEY: str = env.str("HUGGINGFACE_KEY")

    @classmethod
    def validate(cls):
        if not cls.SUPABASE_URL or not cls.SUPABASE_KEY:
            raise ValueError("Les variables d'environnement SUPABASE_URL et SUPABASE_KEY sont requises.")
    
Settings.validate()
