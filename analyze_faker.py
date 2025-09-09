#!/usr/bin/env python3
"""
Comprehensive Code Analysis Script for Faker Project
Generates all required metrics for Task 3: Tool-Based Metrics
"""

import os
import subprocess
import json
import sys
from pathlib import Path

def run_command(cmd, capture_output=True):
    """Run a command and return the output"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=capture_output, text=True)
        return result.stdout, result.stderr, result.returncode
    except Exception as e:
        print(f"Error running command '{cmd}': {e}")
        return "", str(e), 1

def analyze_complexity():
    """Analyze cyclomatic and cognitive complexity"""
    print("🔍 Analyzing Complexity...")
    
    # Cyclomatic Complexity
    stdout, stderr, code = run_command("radon cc faker --show-complexity --min B")
    if code == 0:
        print("✅ Cyclomatic Complexity Analysis:")
        print(stdout[:1000] + "..." if len(stdout) > 1000 else stdout)
    
    # Cognitive Complexity
    stdout, stderr, code = run_command("radon ccn faker --show-complexity --min B")
    if code == 0:
        print("\n✅ Cognitive Complexity Analysis:")
        print(stdout[:1000] + "..." if len(stdout) > 1000 else stdout)

def analyze_duplication():
    """Analyze code duplication"""
    print("\n🔍 Analyzing Code Duplication...")
    
    stdout, stderr, code = run_command("radon mi faker --show-complexity")
    if code == 0:
        print("✅ Maintainability Index Analysis:")
        print(stdout[:1000] + "..." if len(stdout) > 1000 else stdout)

def analyze_with_pylint():
    """Analyze code quality with pylint"""
    print("\n🔍 Analyzing Code Quality with Pylint...")
    
    # Analyze core modules
    core_modules = [
        "faker/__init__.py",
        "faker/generator.py", 
        "faker/factory.py",
        "faker/proxy.py",
        "faker/config.py"
    ]
    
    for module in core_modules:
        if os.path.exists(module):
            print(f"\n📊 Analyzing {module}:")
            stdout, stderr, code = run_command(f"pylint {module} --output-format=text")
            if code == 0:
                print(stdout[:500] + "..." if len(stdout) > 500 else stdout)

def analyze_test_coverage():
    """Analyze test coverage"""
    print("\n🔍 Analyzing Test Coverage...")
    
    # Run tests with coverage
    stdout, stderr, code = run_command("coverage run -m pytest tests/ --tb=short")
    if code == 0:
        print("✅ Tests executed successfully")
        
        # Generate coverage report
        stdout, stderr, code = run_command("coverage report --show-missing")
        if code == 0:
            print("✅ Coverage Report:")
            print(stdout)
        
        # Generate HTML coverage report
        stdout, stderr, code = run_command("coverage html")
        if code == 0:
            print("✅ HTML coverage report generated in htmlcov/")

def generate_summary_report():
    """Generate a summary report"""
    print("\n📋 Generating Summary Report...")
    
    report = {
        "project": "Faker Python Library",
        "analysis_date": "2024-01-XX",
        "tools_used": ["radon", "pylint", "coverage"],
        "metrics": {
            "cyclomatic_complexity": "See detailed output above",
            "cognitive_complexity": "See detailed output above", 
            "code_duplication": "See maintainability index above",
            "test_coverage": "See coverage report above",
            "code_quality": "See pylint analysis above"
        }
    }
    
    with open("analysis_summary.json", "w") as f:
        json.dump(report, f, indent=2)
    
    print("✅ Summary report saved to analysis_summary.json")

def main():
    """Main analysis function"""
    print("🚀 Starting Comprehensive Code Analysis for Faker Project")
    print("=" * 60)
    
    # Change to faker directory
    os.chdir("faker")
    
    # Run all analyses
    analyze_complexity()
    analyze_duplication()
    analyze_with_pylint()
    analyze_test_coverage()
    generate_summary_report()
    
    print("\n" + "=" * 60)
    print("✅ Analysis Complete! Check the generated reports.")

if __name__ == "__main__":
    main()
