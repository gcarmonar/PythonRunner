#!/usr/bin/env python3
"""
Sample Python script for demonstration purposes.
This script processes command line arguments and displays them in various formats.
"""
import sys
import json
from datetime import datetime

def main():
    """Main function that processes command line arguments"""
    
    print("=" * 50)
    print("Python Script Runner - Sample Script")
    print("=" * 50)
    print()
    
    # Display execution info
    print(f"Execution time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Python version: {sys.version.split()[0]}")
    print(f"Script: {sys.argv[0]}")
    print()
    
    # Process arguments
    args = sys.argv[1:]  # Skip script name
    
    if not args:
        print("No arguments provided.")
        print()
        print("Usage examples:")
        print("  python sample_script.py Hello World")
        print("  python sample_script.py 42 3.14159")
        print("  python sample_script.py \"Hello World\" 123")
        return
    
    print(f"Number of arguments: {len(args)}")
    print()
    
    # Display arguments with analysis
    print("Arguments Analysis:")
    print("-" * 30)
    
    for i, arg in enumerate(args, 1):
        print(f"Arg {i}: '{arg}'")
        print(f"  Type: {type(arg).__name__}")
        print(f"  Length: {len(arg)} characters")
        
        # Try to detect data type
        if arg.isdigit():
            print(f"  Detected as: Integer ({int(arg)})")
        elif arg.replace('.', '').replace('-', '').isdigit() and arg.count('.') <= 1:
            try:
                float_val = float(arg)
                print(f"  Detected as: Float ({float_val})")
            except ValueError:
                print(f"  Detected as: String")
        elif arg.lower() in ['true', 'false']:
            print(f"  Detected as: Boolean ({arg.lower() == 'true'})")
        else:
            print(f"  Detected as: String")
        print()
    
    # Create summary
    summary = {
        "total_args": len(args),
        "arguments": args,
        "character_count": sum(len(arg) for arg in args),
        "execution_time": datetime.now().isoformat(),
        "longest_arg": max(args, key=len) if args else None,
        "shortest_arg": min(args, key=len) if args else None
    }
    
    print("Summary (JSON format):")
    print("-" * 30)
    print(json.dumps(summary, indent=2))
    print()
    
    # Processing examples
    print("Processing Examples:")
    print("-" * 30)
    
    # Join all arguments
    joined = " ".join(args)
    print(f"Joined: '{joined}'")
    
    # Reverse each argument
    reversed_args = [arg[::-1] for arg in args]
    print(f"Reversed: {reversed_args}")
    
    # Count unique characters
    unique_chars = set("".join(args))
    print(f"Unique characters: {len(unique_chars)} ({sorted(unique_chars)})")
    
    # Word count
    word_count = len(" ".join(args).split())
    print(f"Word count: {word_count}")
    
    print()
    print("=" * 50)
    print("Script execution completed successfully!")
    print("=" * 50)

if __name__ == "__main__":
    main()
