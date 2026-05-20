from fastartisan.core.naming import pluralize, to_camel, to_pascal, to_snake


def test_name_conversion():
    assert to_snake("UserProfile") == "user_profile"
    assert to_pascal("user-profile") == "UserProfile"
    assert to_camel("user_profile") == "userProfile"
    assert pluralize("user") == "users"
    assert pluralize("users") == "users"
    assert pluralize("category") == "categories"
