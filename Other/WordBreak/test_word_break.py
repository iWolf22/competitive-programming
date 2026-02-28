import pytest
from word_break import Solution


@pytest.fixture
def sol():
    return Solution()


def test_example_abab(sol):
    """abab from [ab, ab, aba, b] -> 3 ways: ab+ab (x2), aba+b"""
    assert sol.solution("abab", ["ab", "ab", "aba", "b"]) == 3


def test_empty_string(sol):
    """Empty string can be formed in 1 way (no words)."""
    assert sol.solution("", []) == 1


def test_single_word_match(sol):
    """String equals one word -> 1 way."""
    assert sol.solution("foo", ["foo"]) == 1


def test_single_word_no_match(sol):
    """String not in dict -> 0 ways."""
    assert sol.solution("bar", ["foo", "baz"]) == 0


def test_no_way_to_form(sol):
    """Dict words don't concatenate to string -> 0."""
    assert sol.solution("abc", ["a", "d"]) == 0
    assert sol.solution("abcd", ["ab", "x", "y"]) == 0  # no way to form "abcd"


def test_two_distinct_ways(sol):
    """Two different decompositions."""
    # "ab" + "ab" or "a" + "b" + "ab" or "a" + "ba" + "b" etc. - keep it simple
    # "aaa" with ["a","a","a"] -> 3! = 6 ways (each a used once)
    assert sol.solution("aaa", ["a", "a", "a"]) == 6


def test_one_copy_each(sol):
    """Each word used once, single path."""
    assert sol.solution("leetcode", ["leet", "code"]) == 1


def test_reuse_prefix(sol):
    """Overlapping prefixes: cat + cats vs cats (single word)."""
    assert sol.solution("cats", ["cat", "cats", "s"]) == 2  # cat+s, cats


def test_duplicate_word_multiple_ways(sol):
    """Two copies of same word -> 2 ways for abab-style."""
    assert sol.solution("abab", ["ab", "ab"]) == 2  # first ab + second ab, or vice versa


# --- Additional tests ---


def test_empty_dict_non_empty_string(sol):
    """Non-empty string with no words -> 0."""
    assert sol.solution("a", []) == 0
    assert sol.solution("hello", []) == 0


def test_single_char_in_dict(sol):
    """Single character string, word in dict -> 1."""
    assert sol.solution("a", ["a"]) == 1
    assert sol.solution("x", ["x", "y", "z"]) == 1


def test_single_char_not_in_dict(sol):
    """Single character not in dict -> 0."""
    assert sol.solution("q", ["a", "b"]) == 0


def test_two_chars_same_word(sol):
    """Two chars formed by one word -> 1."""
    assert sol.solution("xx", ["xx"]) == 1


def test_two_chars_two_copies(sol):
    """Two chars, two copies of that single char -> 2 ways."""
    assert sol.solution("xx", ["x", "x"]) == 2


def test_four_aas_two_aa(sol):
    """'aaaa' with two 'aa' -> 2 ways (which copy at 0, which at 2)."""
    assert sol.solution("aaaa", ["aa", "aa"]) == 2


def test_char_not_in_any_word(sol):
    """String contains character that no word has -> 0."""
    assert sol.solution("xyz", ["ab", "cd"]) == 0
    assert sol.solution("axb", ["a", "b"]) == 0


def test_three_segments_duplicates(sol):
    """'abc' with two of each letter -> 8 ways (2*2*2)."""
    assert sol.solution("abc", ["a", "a", "b", "b", "c", "c"]) == 8


def test_abab_four_letters(sol):
    """'abab' with ['a','b','a','b'] -> 4 ways (2 choices for first a, 2 for first b)."""
    assert sol.solution("abab", ["a", "b", "a", "b"]) == 4


def test_insufficient_copies(sol):
    """Need more copies of a letter than available -> 0."""
    assert sol.solution("aaa", ["a", "a"]) == 0
    assert sol.solution("aaaa", ["aa"]) == 0


def test_pineapple_two_ways(sol):
    """'pineapple' as pine+apple or pi+ne+apple -> 2 ways."""
    assert sol.solution("pineapple", ["pine", "pi", "ne", "apple"]) == 2


def test_longer_single_path(sol):
    """Long string, single decomposition."""
    assert sol.solution("foobarbaz", ["foo", "bar", "baz"]) == 1


def test_prefix_chain(sol):
    """Words are prefixes of each other; only one full match."""
    assert sol.solution("abcd", ["a", "ab", "abc", "abcd"]) == 1


def test_same_word_three_times(sol):
    """'xxx' with ['x','x','x'] -> 3! = 6."""
    assert sol.solution("xxx", ["x", "x", "x"]) == 6


def test_two_words_same_start(sol):
    """Same prefix: can use 'abc' as one word or 'ab'+'c'; 'abcc' only as 'abc'+'c'."""
    assert sol.solution("abc", ["ab", "abc", "c"]) == 2  # "abc" or "ab"+"c"
    assert sol.solution("abcc", ["ab", "abc", "c"]) == 1  # abc + c
