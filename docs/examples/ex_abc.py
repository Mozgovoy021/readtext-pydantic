import abc

from pydantic import BaseModel


class FooBarModel(BaseModel, abc.ABC):
    a: str
    b: int

    @abc.abstractmethod
    def my_abstract_method(self):
        pass


class FooBarImpl(FooBarModel):
    def my_abstract_method(self):
        return self.a * self.b


print(FooBarImpl(a='x', b=3).my_abstract_method())
# > xxx
FooBarModel(a='x', b=3)
# will raise TypeError: Can't instantiate abstract class FooBarModel...
