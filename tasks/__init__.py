import sys

# --- Import tasks ---
# Ensure 'hn_fabfile' is installed or accessible in the Python environment.
try:
    from hn_fabfile.local import tasks as namespace  # noqa: F401

except ImportError:
    print(
        "Error: Could not import tasks from hn_fabfile.local -- "
        "Ensure 'hn_fabfile' is installed or accessible in your Python environment.",
        file=sys.stderr,
    )
    sys.exit(1)  # Exit if essential tasks cannot be imported
