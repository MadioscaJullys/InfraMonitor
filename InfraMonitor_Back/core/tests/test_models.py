def test_userresponse_from_orm():
    from users.users_schema import UserResponse

    # Simulate a SQLAlchemy-like object with attributes
    class DummyUser:
        def __init__(self, id, nome, email, role_id=None):
            self.id = id
            self.nome = nome
            self.email = email
            self.role_id = role_id

    obj = DummyUser(1, "Alice", "alice@example.com", None)

    # Pydantic v2: use model_validate to populate from an object when model_config.from_attributes=True
    ur = UserResponse.model_validate(obj)

    assert ur.id == 1
    assert ur.nome == "Alice"
    assert ur.email == "alice@example.com"
