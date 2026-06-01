import tempfile
import subprocess
import os

def security_scan(code):

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".py",
            mode="w",
            encoding="utf-8"
        ) as temp_file:

            temp_file.write(code)
            temp_path = temp_file.name

        result = subprocess.run(
            ["bandit", "-r", temp_path],
            capture_output=True,
            text=True
        )

        os.remove(temp_path)

        return result.stdout

    except Exception as e:
        return f"Security scan failed: {e}"