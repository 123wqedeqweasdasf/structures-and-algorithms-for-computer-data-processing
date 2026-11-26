import unittest

from main import Component, make_barrel


class TestPrototype(unittest.TestCase):
    def setUp(self) -> None:
        self.barrel = make_barrel()

    def change_barrel(self) -> None:
        self.barrel.collider.width = 48
        self.barrel.sprite.image = "new_barrel.png"
        self.barrel.components[0].value = 50
        self.barrel.components.append(Component("Вес", 20))

    def test_deep_copies_keep_old_values(self) -> None:
        first = self.barrel.clone()
        second = self.barrel.clone()

        self.change_barrel()

        for barrel in [first, second]:
            self.assertEqual(barrel.collider.width, 32)
            self.assertEqual(barrel.sprite.image, "barrel.png")
            self.assertEqual(barrel.components, [Component("Прочность", 100)])

    def test_shallow_copies_share_changes(self) -> None:
        first = self.barrel.shallow_clone()
        second = self.barrel.shallow_clone()

        self.change_barrel()

        self.assertIsNot(first, second)
        for barrel in [first, second]:
            self.assertIsNot(barrel, self.barrel)
            self.assertEqual(barrel.collider.width, 48)
            self.assertEqual(barrel.sprite.image, "new_barrel.png")
            self.assertEqual(
                barrel.components,
                [Component("Прочность", 50), Component("Вес", 20)],
            )

    def test_changing_one_deep_copy_leaves_others_intact(self) -> None:
        first = self.barrel.clone()
        second = self.barrel.clone()

        first.collider.width = 64

        self.assertEqual(self.barrel.collider.width, 32)
        self.assertEqual(second.collider.width, 32)


if __name__ == "__main__":
    unittest.main(verbosity=2)
