#!/usr/bin/env python
"""mapper.py"""

import sys

def read_input(file):
    for line in file:
        yield line.split()

def main(separator='\t'):
    data = read_input(sys.stdin)
    for words in data:
        for word in words:
            word = word.rstrip('.,')
            word = word.lower()
            print('%s%s%d' % (word, separator, 1))

if __name__ == "__main__":
    main()
