from user_backend.schemas.user import CreateUser, UpdateUser


def test_create_user_with_explicit_gender():
    user = CreateUser(name="Иван", age=25, male=True)
    assert user.male is True
    assert user.age == 25


def test_create_user_default_gender_is_female():
    user = CreateUser(name="Мария", age=30)
    assert user.male is False


def test_update_user_partial_fields():
    user = UpdateUser(name="Пётр")
    assert user.name == "Пётр"
    assert user.age is None
    assert user.male is None


def test_update_user_with_gender():
    user = UpdateUser(name="Анна", male=False)
    assert user.male is False
