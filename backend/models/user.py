#exemplo nome email senha #
# models/user.py

from pydantic import BaseModel


class User(BaseModel):
    name: str
    income: float
    expenses: float