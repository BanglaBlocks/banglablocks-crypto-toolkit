from converter import convert


def test_convert():
    assert convert(0.0063, 466) == 2.94 or round(convert(0.0063, 466), 2) == 2.94
    assert convert(1, 1) == 1
    assert convert(2, 50) == 100


if __name__ == "__main__":
    test_convert()
    print("All tests passed")