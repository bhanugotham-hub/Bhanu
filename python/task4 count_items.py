items = ["good", "bad", "good", "defect","defect", "good", "bad"]
good = 0
defect = 0
for i in items:
    if i == "good":
        good += 1
    else:
        defect += 1

print("Good:", good)
print("Defects:", defect)