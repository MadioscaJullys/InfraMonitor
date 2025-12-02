def test_userresponse_from_orm():
    from domain.users.users_schema import UserResponse

    class DummyUser:
        def __init__(self, id, nome, email, role_id=None):
            self.id = id
            self.nome = nome
            self.email = email
            self.role_id = role_id

    obj = DummyUser(1, "Alice", "alice@example.com", None)

    ur = UserResponse.model_validate(obj)

    assert ur.id == 1
    assert ur.nome == "Alice"
    assert ur.email == "alice@example.com"
