"""Libraries"""
from kvs.modules.console import Console

"""Functions"""
def link(parser):
    g = parser.add_mutually_exclusive_group(required=True)
    g.add_argument("--krb", metavar="name", type=str)
    g.add_argument("--klb", metavar="name", type=str)
    parser.add_argument("--bundle", choices=["none", "AppBasic", "GameBasic"])

def main():
    pass