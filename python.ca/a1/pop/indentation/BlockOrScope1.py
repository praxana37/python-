def uproc():
    print("Sub-program(uproc) indentation")
    return


def ufunc():
    print("Sub-program (ufunc) indention")
    return 0


print("Main program started")

uproc()

ufunc()

print("Main program ended")

'''
Main program started
Sub-program(uproc) indentation
Sub-program (ufunc) indention
Main program ended
'''
