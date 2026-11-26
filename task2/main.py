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


def main() -> None:
    barrel = make_barrel()

    level: dict[tuple[int, int], GameObject] = {
        (1, 1): barrel.clone(),
        (2, 1): barrel.clone(),
        (1, 2): barrel.shallow_clone(),
        (2, 2): barrel.shallow_clone(),
    }

    print(f"До правки ширина заготовки и всех бочек — {barrel.collider.width}.")
    barrel.collider.width = 48

    print(f"После правки ширина заготовки — {barrel.collider.width}.")
    print("Глубокие копии:")
    for cell in [(1, 1), (2, 1)]:
        print(f"  Бочка {cell}: ширина {level[cell].collider.width}")

    print("Поверхностные копии:")
    for cell in [(1, 2), (2, 2)]:
        print(f"  Бочка {cell}: ширина {level[cell].collider.width}")


if __name__ == "__main__":
    main()
