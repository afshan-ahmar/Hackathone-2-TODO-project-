"""Main entry point for the Todo application."""
from .cli import TodoCLI


def main():
    """Main function to run the todo application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()