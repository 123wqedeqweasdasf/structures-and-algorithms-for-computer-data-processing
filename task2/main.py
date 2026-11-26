from abc import ABC, abstractmethod
from copy import copy, deepcopy
from dataclasses import dataclass
from typing import Self


class Prototype(ABC):
    @abstractmethod
    def clone(self) -> Self:
        ...

    @abstractmethod
    def shallow_clone(self) -> Self:
        ...


@dataclass
class Sprite:
    image: str


@dataclass
class Collider:
    width: int
    height: int


@dataclass
class Component:
    name: str
    value: int


@dataclass
class GameObject(Prototype):
    sprite: Sprite
    collider: Collider
    components: list[Component]

    def clone(self) -> Self:
        return deepcopy(self)

    def shallow_clone(self) -> Self:
        return copy(self)


def make_barrel() -> GameObject:
    return GameObject(
        Sprite("barrel.png"),
        Collider(32, 40),
        [Component("Прочность", 100)],
    )
