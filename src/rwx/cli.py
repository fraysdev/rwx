import argparse

def initiate_cli():
    parser = argparse.ArgumentParser(
        prog="rwx",
        description="The app for viewing file content",
    )
    parser.add_argument("file")

    return parser.parse_known_args()
