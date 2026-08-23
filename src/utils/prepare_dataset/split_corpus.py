import re

def split_corpus(line: str):
    if not line:
        return None
    line = line.replace('.', '\n')
    line = line.replace(',', '\n')
    line = line.replace('،', '\n')
    line = line.replace(':', '\n')
    line = line.replace(';', '\n')
    line = line.replace('؛', '\n')
    line = line.replace('?', '\n')
    line = line.replace('(', '\n') 
    line = line.replace(')', '\n')
    line = line.replace('[', '\n')
    line = line.replace(']', '\n')
    line = line.replace('{', '\n')
    line = line.replace('}', '\n')
    line = line.replace('«', '\n')
    line = line.replace('»', '\n')
    
    return line.split("\n")


# # Before it was: 
    # line = line.replace('.', '.\n')
    # line = line.replace(',', ',\n')
    # line = line.replace('،', '،\n')
    # line = line.replace(':', ':\n')
    # line = line.replace(';', ';\n')
    # line = line.replace('؛', '؛\n')
    # line = line.replace('(', '\n(')
    # line = line.replace(')', ')\n')
    # line = line.replace('[', '\n[')
    # line = line.replace(']', ']\n')
    # line = line.replace('{', '\n{')
    # line = line.replace('}', '}\n')
    # line = line.replace('«', '\n«')
    # line = line.replace('»', '»\n')
    # line = line.replace('?', '?\n')