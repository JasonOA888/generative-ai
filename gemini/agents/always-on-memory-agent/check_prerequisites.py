#!/usr/bin/env python3
"""
Prerequisite checker for Always-On Memory Agent.
Run this before starting the agent to ensure all dependencies are installed.

Usage:
    python check_prerequisites.py
"""

import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check Python version >= 3.10."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print(f"❌ Python 3.10+ required, found {version.major}.{version.minor}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True


def check_dependencies():
    """Check required Python packages."""
    required = [
        ("aiohttp", "aiohttp"),
        ("google.adk", "google-adk"),
        ("google.genai", "google-genai"),
        ("streamlit", "streamlit"),
    ]
    
    all_ok = True
    for module_name, package_name in required:
        try:
            __import__(module_name)
            print(f"✅ {package_name}")
        except ImportError:
            print(f"❌ {package_name} - install with: pip install {package_name}")
            all_ok = False
    
    return all_ok


def check_env_vars():
    """Check required environment variables."""
    import os
    
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if api_key:
        print("✅ GOOGLE_API_KEY or GEMINI_API_KEY is set")
        return True
    else:
        print("❌ GOOGLE_API_KEY or GEMINI_API_KEY not set")
        print("   Get your API key from https://aistudio.google.com/")
        return False


def main():
    """Run all prerequisite checks."""
    print("=" * 60)
    print("Always-On Memory Agent - Prerequisite Check")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Environment Variables", check_env_vars),
    ]
    
    results = {}
    for name, check_func in checks:
        print(f"\n{name}:")
        results[name] = check_func()
    
    print("\n" + "=" * 60)
    if all(results.values()):
        print("✅ All prerequisites met! You can run the agent:")
        print("   python agent.py")
        return 0
    else:
        print("❌ Some prerequisites are missing. Please fix the issues above.")
        print("\nQuick fix:")
        print("   pip install -r requirements.txt")
        print("   export GOOGLE_API_KEY='your-api-key'")
        return 1


if __name__ == "__main__":
    sys.exit(main())
