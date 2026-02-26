# Line Count of Shakespeare Txt File.
# Activity 1.

with open('t8.shakespeare.txt', 'r') as fl:
    ln = fl.readlines()
    ln_total = len(ln)
    
    print(" ")
    print("[]======================================================[]")
    print("||                                                      ||")
    print("||   Total Line Count of 't8.shakespeare.txt': " + str(ln_total) + "   ||")
    print("||                                                      ||")
    print("[]======================================================[]")
    print(" ")
    
    
    