from user_backend.models.user import User


def test_user_model_fields():
    user = User(name="Иван", age=20, male=True)
    assert user.name == "Иван"
    assert user.age == 20
    assert user.male is True
