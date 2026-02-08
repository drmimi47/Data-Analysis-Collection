import pytest
from wordle import (
    validate_guess,
    check_guess,
    is_valid_word,
)

# Word list for testing
WORD_LIST = [
    "crane", "apple", "hello", "world", "python", 
    "house", "water", "light", "music", "dream",
    "happy", "smile", "peace", "heart", "brain",
    "table", "chair", "phone", "paper", "green"
]


# =============================================================================
# PART 1: BASIC TESTING 
# =============================================================================
# Note: Each test function can contain multiple related assertions.
# This is standard practice - you're testing the same function with different
# inputs to verify it handles various scenarios correctly.

def test_validate_guess():
    """
    Test the validate_guess function with various inputs.
    
    Tests include:
    - Valid guesses (correct length, lowercase, alphabetic)
    - Invalid guesses (wrong length, uppercase, non-alphabetic)
    - Edge cases (empty string, None, non-string inputs)
    """
    # Valid guesses - should return True
    assert validate_guess('crane') == True, "Valid 5-letter lowercase word should pass"
    assert validate_guess('hello') == True, "Valid 5-letter lowercase word should pass"
    assert validate_guess('world') == True, "Valid 5-letter lowercase word should pass"
    
    # Invalid - uppercase letters (must be lowercase)
    assert validate_guess('CRANE') == False, "Uppercase letters should fail"
    assert validate_guess('CrAnE') == False, "Mixed case letters should fail"
    
    # Invalid - wrong length
    assert validate_guess('cran') == False, "4-letter word should fail"
    assert validate_guess('cranes') == False, "6-letter word should fail"
    assert validate_guess('ab') == False, "2-letter word should fail"
    assert validate_guess('') == False, "Empty string should fail"
    
    # Invalid - non-alphabetic characters
    assert validate_guess('cra e') == False, "Word with space should fail"
    assert validate_guess('cra1e') == False, "Word with number should fail"
    assert validate_guess('cra-e') == False, "Word with hyphen should fail"
    assert validate_guess('cra!e') == False, "Word with special character should fail"
    
    # Invalid - wrong type
    assert validate_guess(None) == False, "None should fail"
    assert validate_guess(12345) == False, "Number should fail"
    assert validate_guess(['c', 'r', 'a', 'n', 'e']) == False, "List should fail"
    
    # Test with custom word length
    assert validate_guess('cat', word_length=3) == True, "Valid 3-letter word with custom length should pass"
    assert validate_guess('crane', word_length=3) == False, "5-letter word with word_length=3 should fail"


def test_check_guess_basic():
    """
    Test basic check_guess functionality.
    
    Tests include:
    - Perfect match (all green)
    - No matches (all gray)
    - Mixed results (green, yellow, gray combinations)
    - Edge cases (different lengths)
    """
    # Perfect match - all letters correct (all green)
    result = check_guess('crane', 'crane')
    expected = [('c', 'green'), ('r', 'green'), ('a', 'green'), ('n', 'green'), ('e', 'green')]
    assert result == expected, "Perfect match should return all green"
    
    # No matches - no letters in common (all gray)
    result = check_guess('crane', 'blimp')
    expected = [('b', 'gray'), ('l', 'gray'), ('i', 'gray'), ('m', 'gray'), ('p', 'gray')]
    assert result == expected, "No matching letters should return all gray"
    
    # Mixed results - some green, some yellow, some gray
    result = check_guess('crane', 'crate')
    expected = [('c', 'green'), ('r', 'green'), ('a', 'green'), ('t', 'gray'), ('e', 'green')]
    assert result == expected, "Mixed match with green and gray should work correctly"
    
    result = check_guess('crane', 'react')
    expected = [('r', 'yellow'), ('e', 'yellow'), ('a', 'green'), ('c', 'yellow'), ('t', 'gray')]
    assert result == expected, "Mixed match with yellow, green, and gray should work correctly"
    
    # Test with duplicate letters
    result = check_guess('apple', 'paper')
    expected = [('p', 'yellow'), ('a', 'yellow'), ('p', 'green'), ('e', 'yellow'), ('r', 'gray')]
    assert result == expected, "Duplicate letters should be handled correctly"
    
    result = check_guess('eerie', 'keeps')
    expected = [('k', 'gray'), ('e', 'green'), ('e', 'yellow'), ('p', 'gray'), ('s', 'gray')]
    assert result == expected, "Multiple E's in secret word should be handled correctly"
    
    result = check_guess('hello', 'lemon')
    expected = [('l', 'yellow'), ('e', 'green'), ('m', 'gray'), ('o', 'yellow'), ('n', 'gray')]
    assert result == expected, "L in wrong position should be yellow"
    
    # Edge case - different lengths should return empty list
    result = check_guess('crane', 'cra')
    assert result == [], "Different length words should return empty list"
    
    result = check_guess('crane', 'cranes')
    assert result == [], "Different length words should return empty list"
    
    result = check_guess('crane', '')
    assert result == [], "Empty guess should return empty list"


def test_is_valid_word():
    """
    Test the is_valid_word function.
    
    Tests include:
    - Valid words (case insensitive)
    - Invalid words (not in list)
    - Edge cases (empty string, empty word list)
    """
    # Valid words in the list
    assert is_valid_word('crane', WORD_LIST) == True, "Word in list should be valid"
    assert is_valid_word('apple', WORD_LIST) == True, "Word in list should be valid"
    assert is_valid_word('hello', WORD_LIST) == True, "Word in list should be valid"
    assert is_valid_word('python', WORD_LIST) == True, "Word in list should be valid"
    
    # Case insensitive matching
    assert is_valid_word('CRANE', WORD_LIST) == True, "Uppercase word in list should be valid"
    assert is_valid_word('CrAnE', WORD_LIST) == True, "Mixed case word in list should be valid"
    assert is_valid_word('HeLLo', WORD_LIST) == True, "Mixed case word in list should be valid"
    
    # Invalid words not in the list
    assert is_valid_word('house', ['crane', 'apple', 'hello']) == False, "Word not in list should be invalid"
    assert is_valid_word('zzzzz', WORD_LIST) == False, "Non-existent word should be invalid"
    assert is_valid_word('build', WORD_LIST) == False, "Word not in list should be invalid"
    
    # Edge cases
    assert is_valid_word('', WORD_LIST) == False, "Empty string should be invalid"
    assert is_valid_word('crane', []) == False, "Word with empty list should be invalid"
    
    # Test with small custom list
    small_list = ['hello', 'world']
    assert is_valid_word('hello', small_list) == True, "Word in small list should be valid"
    assert is_valid_word('WORLD', small_list) == True, "Uppercase word in small list should be valid"
    assert is_valid_word('crane', small_list) == False, "Word not in small list should be invalid"


# =============================================================================
# PART 2: ADVANCED TESTING
# =============================================================================

@pytest.mark.parametrize("secret_word,guess,expected", [
    # Test case 1: Perfect match - all letters correct (all green)
    ("crane", "crane", [('c', 'green'), ('r', 'green'), ('a', 'green'), ('n', 'green'), ('e', 'green')]),
    
    # Test case 2: No matches - no letters in common (all gray)
    ("crane", "blimp", [('b', 'gray'), ('l', 'gray'), ('i', 'gray'), ('m', 'gray'), ('p', 'gray')]),
    
    # Test case 3: Mixed results - combination of green, yellow, and gray
    ("crane", "crate", [('c', 'green'), ('r', 'green'), ('a', 'green'), ('t', 'gray'), ('e', 'green')]),
    
    # Test case 4: Mixed results with yellow - letters in wrong positions
    ("crane", "react", [('r', 'yellow'), ('e', 'yellow'), ('a', 'green'), ('c', 'yellow'), ('t', 'gray')]),
    
    # Test case 5: Duplicate letters in guess - testing duplicate handling
    ("apple", "paper", [('p', 'yellow'), ('a', 'yellow'), ('p', 'green'), ('e', 'yellow'), ('r', 'gray')]),
    
    # Test case 6: Multiple same letters in secret word
    ("eerie", "keeps", [('k', 'gray'), ('e', 'green'), ('e', 'yellow'), ('p', 'gray'), ('s', 'gray')]),
    
    # Test case 7: Duplicate letter in guess, single in secret
    ("hello", "lemon", [('l', 'yellow'), ('e', 'green'), ('m', 'gray'), ('o', 'yellow'), ('n', 'gray')]),
    
    # Test case 8: All yellow - all letters exist but in wrong positions
    ("world", "drown", [('d', 'yellow'), ('r', 'yellow'), ('o', 'yellow'), ('w', 'yellow'), ('n', 'gray')]),
])
def test_check_guess_comprehensive(secret_word, guess, expected):
    """
    Test check_guess with multiple scenarios using parametrize.
    
    This parametrized test runs once for each set of test parameters provided.
    It covers:
    - Perfect matches (all green)
    - No matches (all gray)
    - Mixed results (green, yellow, gray combinations)
    - Duplicate letter handling
    - Various edge cases
    """
    result = check_guess(secret_word, guess)
    assert result == expected, f"Failed for {secret_word} vs {guess}. Expected {expected}, got {result}"


@pytest.fixture
def common_word_list():
    """
    Fixture providing a list of common 5-letter words for testing.
    
    This fixture can be used by any test function that needs a word list.
    It returns the same WORD_LIST used throughout the tests for consistency.
    """
    return [
        "crane", "apple", "hello", "world", "python", 
        "house", "water", "light", "music", "dream",
        "happy", "smile", "peace", "heart", "brain",
        "table", "chair", "phone", "paper", "green"
    ]


def test_word_list_fixture(common_word_list):
    """
    Test function demonstrating fixture usage.
    
    This test shows how to use the common_word_list fixture.
    It verifies:
    - The fixture provides a valid list
    - The fixture works with is_valid_word function
    - Words in the fixture list are correctly validated
    """
    # Verify the fixture returns a list
    assert isinstance(common_word_list, list), "Fixture should return a list"
    
    # Verify the list is not empty
    assert len(common_word_list) > 0, "Fixture should return a non-empty list"
    
    # Verify all items in the list are strings
    assert all(isinstance(word, str) for word in common_word_list), "All items should be strings"
    
    # Test that is_valid_word works with the fixture
    assert is_valid_word('crane', common_word_list) == True, "Word in fixture list should be valid"
    assert is_valid_word('apple', common_word_list) == True, "Word in fixture list should be valid"
    assert is_valid_word('hello', common_word_list) == True, "Word in fixture list should be valid"
    
    # Test case insensitivity with fixture
    assert is_valid_word('CRANE', common_word_list) == True, "Uppercase word should work with fixture"
    
    # Test invalid word not in fixture
    assert is_valid_word('zzzzz', common_word_list) == False, "Non-existent word should be invalid"


def test_validate_guess_with_fixture(common_word_list):
    """
    Additional test demonstrating fixture usage with validate_guess.
    
    This shows that fixtures can be used across different test functions
    to test different aspects of the Wordle game.
    """
    # Get a valid word from the fixture
    valid_word = common_word_list[0]
    
    # Test that a word from the fixture passes validation
    assert validate_guess(valid_word.lower()) == True, "Word from fixture should pass validation"
    
    # Test multiple words from the fixture
    for word in common_word_list[:5]:
        if len(word) == 5 and word.islower():
            assert validate_guess(word) == True, f"{word} from fixture should pass validation"
