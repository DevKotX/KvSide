# Copyright (c) 2026 DevKotX
"""Libraries"""
from kvs.modules.console import Console

"""Functions"""
def main():
    Console.write("----------List of commands----------", color="cyan")
    Console.write("")
    Console.write("Project Commands: ", color="green")
    Console.write("    - run:   Run the project")
    Console.write("    - test:  Test the project")
    Console.write("    - init:  Initialize a new project")
    Console.write("    - info:  Display project information")
    Console.write("    - into:  Enter the project environment")
    Console.write("    - build: Build the project to a bundle")
    Console.write("    - list-bundles: List all the projects (bundles)")

    Console.write("")
    Console.write("Installation Commands: ", color="green")
    Console.write("    - show:      Show the installation information")
    Console.write("    - clean:     Clean the installation information")
    Console.write("    - share:     Share the installation information")
    Console.write("    - search:    Search for a specific dependency")
    Console.write("    - receive:   Receive the installation information")
    Console.write("    - install:   Install the plugin dependencies")
    Console.write("    - include:   Include the plugin dependencies")
    Console.write("    - extract:   Extract the plugin dependencies")
    Console.write("    - download:  Download the plugin dependencies")
    Console.write("    - uninstall: Uninstall the plugin dependencies")
    Console.write("    - list-installed: List all the installed dependencies")

    Console.write("")
    Console.write("Other Commands: ", color="green")
    Console.write("    - help:    show the help information")
    Console.write("    - task:    run a project task")
    Console.write("    - link:    link with other device using kdl link tool")
    Console.write("    - unlink:  unlink with other device using kdl link tool")
    Console.write("    - config:  edit KvSide configuration file")
    Console.write("    - version: show the current version of KvSide")

    return 0