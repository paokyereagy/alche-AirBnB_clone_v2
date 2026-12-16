#!/usr/bin/python3
"""Entry point for the HBNB command interpreter."""
import cmd


class HBNBCommand(cmd.Cmd):
    """Command processor for the AirBnB console."""

    prompt = "(hbnb) "

    def precmd(self, line):
        """Normalize whitespace-only lines before command dispatch."""
        if not line.strip():
            return ""
        return line

    def do_quit(self, arg):
        """Quit command to exit the program."""
        return True

    def do_EOF(self, arg):
        """EOF command to exit the program."""
        print()
        return True

    def emptyline(self):
        """Do nothing on an empty line."""
        pass


if __name__ == '__main__':
    HBNBCommand().cmdloop()
