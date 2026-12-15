
cap = int(input("Enter bucket size: "))
process = int(input("Enter processing rate: "))
nsec = int(input("Enter number of seconds: "))

inp = []

for i in range(nsec):
    inp.append(int(input(f"Enter packet size at {i+1} sec: ")))

count = 0

print("\nSecond\tReceived\tSent\tLeft\tDropped")

for i in range(nsec):
    count += inp[i]

    drop = max(0, count - cap)
    count = min(count, cap)

    sent = min(count, process)
    count -= sent

    print(f"{i+1}\t{inp[i]}\t\t{sent}\t{count}\t{drop}")

while count > 0:
    sent = min(count, process)
    count -= sent

    print(f"{i+2}\t0\t\t{sent}\t{count}\t0")
    i += 1
