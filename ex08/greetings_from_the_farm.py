import cowsay

def greeting(name: str) -> None:
    """
    receives a name and prints a greeting with a draw of a cow
    """
    cowsay.cow('Hello ' + name)