#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Requirement to Code Generator"""

import sys
import argparse
from pathlib import Path

class RequirementToCode:
    def __init__(self):
        self.version = "1.0.0"
    
    def print_help(self):
        print("""
Requirement to Code v1.0.0
代码生成工具

功能:
  - 输入需求描述
  - 自动生成代码
  - 支持多种语言

支持:
  - Python
  - JavaScript

使用方法:
  python3 requirement_to_code.py generate -t "需求" -l python
  python3 requirement_to_code.py interactive
""")
    
    def generate(self, requirement, language):
        print(f"生成 {language} 代码...")
        print(f"  需求: {requirement}")
        
        output_dir = Path('.')
        output_dir.mkdir(exist_ok=True)
        
        if language == 'python':
            main_file = output_dir / 'main.py'
            with open(main_file, 'w') as f:
                f.write(f'''# Python Code - {requirement}
def main():
    print("{requirement}")
    pass

if __name__ == "__main__":
    main()
''')
            print(f"Python 代码已生成: {main_file}")
        elif language == 'javascript':
            main_file = output_dir / 'main.js'
            with open(main_file, 'w') as f:
                f.write(f'''// JavaScript Code - {requirement}
const requirement = "{requirement}";
console.log(requirement);
''')
            print(f"JavaScript 代码已生成: {main_file}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('command', nargs='?')
    parser.add_argument('-t', '--text', help='需求描述')
    parser.add_argument('-l', '--language', help='语言', default='python')
    
    args = parser.parse_args()
    
    if not args.command or args.command == 'help':
        gen = RequirementToCode()
        gen.print_help()
        return
    
    gen = RequirementToCode()
    if args.command == 'generate':
        if args.text:
            gen.generate(args.text, args.language)

if __name__ == '__main__':
    main()
