from analyzer.skills import extract_skills


def test_extracts_known_skills():
    result = extract_skills("I have experience with Python, SQL and JavaScript.")

    assert result == {"python", "sql", "javascript"}

def test_ignores_unknown_skills():
    result = extract_skills("I know Python and Terraform.")

    assert result == {"python"}

def test_handles_empty_and_none():
    assert extract_skills("") == set()
    assert extract_skills(None) == set()

def test_handles_empty_and_none():
    assert extract_skills("") == set()
    assert extract_skills(None) == set()
    assert extract_skills("   ") == set()

def test_handles_special_skill_names():
    result = extract_skills("I know C, C++, C#, Node.js and JavaScript.")

    assert result == {"c", "c++", "c#", "node.js", "javascript"}

def test_handles_special_skill_names():
    result = extract_skills("I know C, C++, C#, Node.js and JavaScript.")

    assert result == {"c", "c++", "c#", "node.js", "javascript"}

def test_case_insensitive_matching():
    result = extract_skills("PYTHON, python, PyThOn and SQL")

    assert result == {"python", "sql"}

def test_does_not_duplicate_skills():
    result = extract_skills("Python Python Python SQL SQL")

    assert result == {"python", "sql"}
