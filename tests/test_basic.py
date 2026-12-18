from hello.calc import add


class TestBasicAddition:
    def test_adds_numbers(self) -> None:
        assert add(2, 3) == 5
