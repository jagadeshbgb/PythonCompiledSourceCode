import importlib.util

path = r"C:\jagadeesh\Projects\Python\SourceCodeTesting\sourceCodebinary1\compiled\firstprogram.pyc"

spec = importlib.util.spec_from_file_location(
    "firstprogram",
    path
)

module = importlib.util.module_from_spec(spec)

spec.loader.exec_module(module)
