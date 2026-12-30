## ContextManagers : with
# with, closes the file automatically after execution of the "with" block.

from pathlib import Path
Path("../../notes.txt").write_text("RAG = retrieval + generation")

with open("../../notes.txt") as file:   # the file is closed automatically
    print(file.read())

##Generators : yield
# loads the values lazily, one at a time. Calling the function does not execute it immediately. 
# Each iteration starts execution where it previously paused
# Execute until "yield" word. On pause, it stores the loop var & Position in memory. Resumes back on next iteration.
def stream_tokens(answer: str):
    for word in answer.split():
        yield word                 # returns "word" one value to the caller, then pause

for token in stream_tokens("Agents call tools in a loop"):
    print(token, end=" ")
print()