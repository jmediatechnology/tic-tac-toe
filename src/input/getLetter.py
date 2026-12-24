# Based on getLetter() from pcinput.py by Pieter Spronck
# https://www.spronck.net/pythonbook/
# Licensed under CC BY-NC 3.0: https://creativecommons.org/licenses/by-nc/3.0/
# Changed: an empty line is accepted, so callers can apply a default value.
def getLetter( prompt ): # pragma: no cover
    while True:
        line = input( prompt )
        if line == '':
            return ''
        line = line.strip()
        line = line.upper()
        if len( line ) != 1:
            print( "Please enter exactly one character" )
            continue
        if line < 'A' or line > 'Z':
            print( "Please enter a letter from the alphabet" )
            continue
        return line
