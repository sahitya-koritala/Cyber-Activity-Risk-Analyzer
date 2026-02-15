reg_no = input("enter your registration number: ")

D = int(reg_no[-1])

print ("Registration number (D) : ",D)

n = int(input("enter number of scores : "))

scores = [0]*n

for i in range(n):
    scores[i] = int(input("enter the scores : "))
print("scores : ",scores)

low_risk = [0] * n
medium_risk = [0] * n
high_risk = [0] * n
critical_risk = [0] * n

l = 0
m = 0
h = 0
c = 0

ignored_count = 0
valid_count = 0

for i in range(n):
    s = scores[i]

    if s < 0:
        ignored_count = ignored_count+ 1
        print("The score is invalid",s)

    elif s >= 0 and s <= 30:
        low_risk[l] = s
        l = l + 1
        valid_count = valid_count + 1

    elif s >= 31 and s <= 60:
        medium_risk[m] = s
        m = m + 1
        valid_count = valid_count + 1

    elif s >= 61 and s <= 100:
        high_risk[h] = s
        h = h + 1
        valid_count = valid_count + 1

    elif s > 100:
        critical_risk[c] = s
        c = c + 1
        valid_count = valid_count + 1

print("Low Risk:", low_risk[:l])
print("Medium Risk:", medium_risk[:m])
print("High Risk:", high_risk[:h])
print("Critical Risk:", critical_risk[:c])

r = 0

if D % 2 == 0:
    print("The low risk has been removed completely ")
    r = l
    l = 0
else:
    print ("The critical risk has been removed completely ")
    r = c
    c = 0

if valid_count > 7:
    print("High Data Volume Detected")
else:
    print("Normal Data Volume")


print("After Filtering")
print("Low Risk:", low_risk[:l])
print("Medium Risk:", medium_risk[:m])
print("High Risk:", high_risk[:h])
print("Critical Risk:", critical_risk[:c])

print("Total Valid Entries:", valid_count)
print("Ignored Entries:", ignored_count)
print("Removed Due to Personalization:", r)
