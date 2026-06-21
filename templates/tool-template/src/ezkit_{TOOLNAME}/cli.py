"""EZkit {TOOLNAME} CLI entry point."""

import argparse
import sys
from . import __version__


def banner():
    """Print tool banner."""
    print(f"""
╔══════════════════════════════════════╗
║  EZkit {'{TOOLNAME}'}  v{__version__}
║  github.com/EZkit-tools
╚══════════════════════════════════════╝
    """)


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        prog=f"ezkit-{'{TOOLNAME}'}",
        description="Description of what this tool does.",
        epilog="Part of EZkit-tools | github.com/EZkit-tools",
    )
    parser.add_argument("-t", "--target", required=True, help="Target to scan")
    parser.add_argument("-o", "--output", help="Output file path")
    parser.add_argument("--threads", type=int, default=5, help="Number of threads (default: 5)")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser.parse_args()


def main():
    """Main entry point."""
    args = parse_args()
    banner()
    # Tool logic goes here
    print(f"[*] Target: {args.target}")
    print(f"[*] Running...")


if __name__ == "__main__":
    main()
