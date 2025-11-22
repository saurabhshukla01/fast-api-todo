import os
from sqlalchemy import text
from app.database.connection import SessionLocal

def fresh():
    db = SessionLocal()

    print("🧨 Disabling Foreign Key checks...")
    db.execute(text("SET FOREIGN_KEY_CHECKS = 0;"))
    db.commit()

    print("🧨 Truncating all tables...")
    tables = ["todos", "users"]   # ORDER matters! child → parent

    for table in tables:
        print(f" - Truncating {table}")
        db.execute(text(f"TRUNCATE TABLE {table};"))

    print("🔒 Enabling Foreign Key checks...")
    db.execute(text("SET FOREIGN_KEY_CHECKS = 1;"))
    db.commit()

    print("🔄 Dropping ALL migrations...")
    os.system("alembic downgrade base")

    print("🚀 Running migrations again...")
    os.system("alembic upgrade head")

    print("🌱 Running seeders now...")

    # Import AFTER migrations
    from app.database.seeders.user_seeder import UserSeeder
    from app.database.seeders.todo_seeder import TodoSeeder
    from app.models.user import User

    # Run User Seeder
    UserSeeder.run(db)

    # Get Users
    users = db.query(User).all()

    # Run Todo Seeder with users
    TodoSeeder.run(db, users)

    db.close()
    print("🎉 Fresh DB + Seeder Completed Successfully!")

if __name__ == "__main__":
    fresh()
