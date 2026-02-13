from utils.db_api.sqllite import Database


def test():
    db = Database(path_to_db='test.db')
    db.create_table_users()

    db.add_user(id=1, name="One", email="email", language='ru')
    db.add_user(id=2, name="Olim", email="olim@gmail.com", language='uz')
    db.add_user(id=3, name=1, email=1)
    db.add_user(id=4, name=1, email=1)
    db.add_user(id=5, name="John", email="john@mail.com")

    users = db.select_all_users()
    print(f"Barcha foydalanuvchilar: {users}")

    user = db.select_user(name="John", id=5)
    print(f"Bitta foydalanuvchini ko'rish: {user}")


test()
