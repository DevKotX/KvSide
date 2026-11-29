# Copyright (c) 2026 DevKotX
"""Libraries"""
import sys
import pkgutil
import argparse
import importlib
# Modules
from kvs import commands
from kvs.modules.console import Console
"""Classes"""
class Main:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="KvSide Command Line Interface")
        self.subparsers = self.parser.add_subparsers(title="Commands", dest="command")
        self.commands_dict = self._load_commands()
        self._link_commands(self.commands_dict)
        self.parser.error = self._show_error
    def run(self):
        args = self.parser.parse_args()
        try: 
            if not args.command: return self._show_help()
            return args.handler(args)
        except KeyboardInterrupt: return 130
    def _show_help(self):
        function = self.commands_dict.get("help")
        return function.main() if function else self.parser.print_help()
    def _show_error(self, message):
        #LATER ...
        sys.exit(2)
    def _link_commands(self, commands_dict):
        for command_name, command_module in commands_dict.items():
            parser = self.subparsers.add_parser(command_name)
            if hasattr(command_module, "link"):
                command_module.link(parser)
            parser.set_defaults(func=command_module.main)
    def _load_commands(self):
        loaded_commands = {}
        for _, module_name, is_pkg in pkgutil.iter_modules(commands.__path__):
            if is_pkg or module_name.startswith("_"):
                continue
            module = importlib.import_module(f"kvs.commands.{module_name}")
            if hasattr(module, "main"): loaded_commands[module_name.replace("_", "-")] = module
        return loaded_commands
if __name__ == "__main__":
    sys.exit(Main().run())