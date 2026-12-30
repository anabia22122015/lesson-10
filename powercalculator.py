

print("=== Power Calculator ===")

# ---------- PART 1: ask the two questions ----------
base = int(input("enter your base number"))
exponent = int(input("enter the power of the base "))




# ---------- PART 2: the running total ----------
result = int(1)



# ---------- PART 3 + 4: the loop that multiplies ----------
for i in range(1, exponent + 1):
    result= result * base
print("step",i,":result =",result)


# ---------- PART 5: the answer ----------
print("\nanswer :", base,"to the power",exponent,"=",result)