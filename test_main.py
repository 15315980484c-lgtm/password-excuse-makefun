from main import LINE


def test_line_within_gate():
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140
    assert LINE.strip()


def test_line_is_single_line():
    assert "\n" not in LINE


def test_entry_file_matches():
    with open("entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    test_line_within_gate()
    test_line_is_single_line()
    test_entry_file_matches()
    print("all tests passed")
