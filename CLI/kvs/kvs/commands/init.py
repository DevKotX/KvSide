# Copyright (c) 2026 DevKotX
"""Libraries"""
import zipfile
from pathlib import Path
# Modules
from kvs.modules.logger import Logger
from kvs.modules.console import Console
from kvs.modules.filesenv import Data_Bundles_Path

"""Variables"""
log_session = "init"
krb_folder = Data_Bundles_Path / "krb"
klb_folder = Data_Bundles_Path / "klb"

"""Functions"""
def link(parser):
    g = parser.add_mutually_exclusive_group(required=True)
    g.add_argument("--krb", metavar="path", type=str)
    g.add_argument("--klb", metavar="path", type=str)
    parser.add_argument("--bundle")
    parser.add_argument("--name", type=str)
    parser.add_argument("--pkg", type=str)
def main(args=None):
    logger = Logger(session_name=log_session, log_level="INFO")
    folder = krb_folder if args.krb else klb_folder
    path = Path(args.krb if args.krb else args.klb).resolve()

    if not args.name:
        args.name = Console.enter("     Enter project name: ", timeout=0.5)
    if not args.pkg:
        args.pkg = Console.enter("     Enter project package name: ", timeout=0.5)
    Console.write("Creating a new project...", timeout=0.5, color="cyan")

    Console.write(f"Create project folder {path.name}", timeout=0.5, color="green")
    path.mkdir(parents=True, exist_ok=True)

    Console.write(f"Extracting bundle files in {path.name}", timeout=0.5, color="green")
    bundle_list = [file.name for file in folder.iterdir() if file.is_file() and file.suffix == ".zip"]
    try:
        bundle = bundle_list[f"{args.bundle}.zip"] if args.bundle else "none.zip"
        bundle_folder = folder / bundle
        with zipfile.ZipFile(bundle_folder, 'r') as zip_ref:
            if not list(path.iterdir()):
                zip_ref.extractall(path)
            else:
                print("err")
                return 1
    except FileNotFoundError:
        return 1

    Console.write("Writing project info", timeout=0.5, color="green")
    with open(path / "RunBundle.ksm", "r") as file:
        content = file.read()
        content = content.replace("{NAME}", args.name)
        content = content.replace("{PACKAGE_NAME}", args.pkg)
        content = content.replace("{BUNDLE_TYPE}", "krb" if args.krb else "klb")
    with open(path / "RunBundle.ksm", "w") as file:
        file.write(content)

    Console.write("Project created successfully!", timeout=0.5, color="cyan")
    return 0