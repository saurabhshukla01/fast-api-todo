from app.database.connection import SessionLocal
from app.database.seeders.user_seeder import UserSeeder
from app.database.seeders.todo_seeder import TodoSeeder

def run_seeders():
    db = SessionLocal()
    try:
        print("🚀 Running seeders manually...")
        UserSeeder.run(db)
        TodoSeeder.run(db)
        print("🎉 Seeders executed successfully!")
    except Exception as e:
        print("❌ Seeder Error:", e)
    finally:
        db.close()

if __name__ == "__main__":
    run_seeders()
