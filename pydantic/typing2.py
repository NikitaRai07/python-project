# it will show error if int value it put in the print statement

from typeguard import typechecked

@typechecked
def greet(user: str) -> str:
    return user

print("users name =", greet(12))  




