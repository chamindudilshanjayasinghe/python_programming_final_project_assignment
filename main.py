# main.py

from repository import Repository
from cup import Cup
from cli import CLI

def main():
    """
    Initializes the application components and starts the CLI.
    """
    # 1. Initialize the Repository (Data Layer)
    repo = Repository()
    
    # 2. Initialize the Cup (Business Logic Layer)
    cup = Cup(repo)
    
    # 3. Initialize and Run the CLI (Interface Layer)
    cli = CLI(cup)
    cli.run()

# Standard Python construct to run the main function [cite: 121, 123, 124, 125]
if __name__ == "__main__":
    main()