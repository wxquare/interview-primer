"""Verify independently extracted business and tooling examples."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

from document_code import ROOT, code_examples, example_source


class BusinessHandbookTests(unittest.TestCase):
    def temporary_directory(self):
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        return tempfile.TemporaryDirectory(prefix="business-runtime-", dir=temporary_root)

    def run_checked(self, command, directory):
        result = subprocess.run(
            command, cwd=directory, capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def test_python_examples_have_valid_syntax(self):
        # Compile only: importing the Redis client would connect to an external service.
        for name, (language, source) in code_examples().items():
            if language == "python":
                with self.subTest(name=name):
                    compile(source, name, "exec")

    def test_cpp_examples_compile_and_demos_run(self):
        compiler = shutil.which(os.environ.get("CXX", "c++"))
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        with self.temporary_directory() as directory:
            work = Path(directory)
            for name, (language, _) in code_examples().items():
                if language != "cpp" or not name.endswith(".cc"):
                    continue
                with self.subTest(name=name):
                    source = example_source(name, expand_includes=True)
                    if not re.search(r"\bint main\s*\(", source):
                        source += "\nint main() {}\n"
                    (work / name).write_text(source)
                    self.run_checked(
                        [compiler, "-std=c++17", "-Wall", "-Wextra", "-pedantic-errors",
                         "-pthread", name, "-o", "example"], work,
                    )
                    self.run_checked([str(work / "example")], work)

    def test_shell_syntax(self):
        shell = shutil.which("bash")
        if not shell:
            self.skipTest("Bash is unavailable")
        with self.temporary_directory() as directory:
            work = Path(directory)
            for name, (language, source) in code_examples().items():
                if language == "bash":
                    with self.subTest(name=name):
                        (work / name).write_text(source)
                        self.run_checked([shell, "-n", name], work)

    def test_javascript_demo(self):
        runtime = shutil.which("node")
        if not runtime:
            self.skipTest("Node.js is unavailable")
        with self.temporary_directory() as directory:
            work = Path(directory)
            name = "react_hook_linked_list.js"
            (work / name).write_text(example_source(name))
            self.run_checked([runtime, name], work)

    def test_go_demo(self):
        runtime = shutil.which("go")
        if not runtime:
            self.skipTest("Go is unavailable")
        with self.temporary_directory() as directory:
            work = Path(directory)
            name = "go_slice_append.go"
            (work / name).write_text(example_source(name))
            self.run_checked([runtime, "run", name], work)

    def test_java_demos(self):
        compiler, runtime = shutil.which("javac"), shutil.which("java")
        if not compiler or not runtime:
            self.skipTest("Java JDK is unavailable")
        if subprocess.run([compiler, "-version"], capture_output=True).returncode:
            self.skipTest("Java launcher has no installed JDK")
        with self.temporary_directory() as directory:
            work = Path(directory)
            names = []
            for name, (language, source) in code_examples().items():
                if language == "java":
                    (work / name).write_text(source)
                    names.append(name)
            self.run_checked([compiler, *names], work)
            for name in names:
                with self.subTest(name=name):
                    self.run_checked([runtime, Path(name).stem], work)
