import pathlib


def test_there_are_python_files():
    py_files = [p for p in pathlib.Path('.').rglob('*.py') if 'venv' not in p.parts and '.git' not in p.parts]
    assert len(py_files) > 0


def test_compile_all_py_files():
    py_files = [p for p in pathlib.Path('.').rglob('*.py') if 'venv' not in p.parts and '.git' not in p.parts]
    for p in py_files:
        source = p.read_text(encoding='utf-8', errors='ignore')
        compile(source, str(p), 'exec')
