'''
import py_compile
py_compile.compile("firstprogram.py")
py_compile.compile("hello.py")
py_compile.compile("world.py")

print("compilation completed!")
'''
import py_compile
py_compile.compile("firstprogram.py",cfile="compiled/firstprogram.pyc")
py_compile.compile("hello.py",cfile="compiled/hello.pyc")
py_compile.compile("world.py",cfile="compiled/world.pyc")

