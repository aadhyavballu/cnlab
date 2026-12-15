
def crcDivision(data, generator):
    data = list(data)
    genLen = len(generator)

    for i in range(len(data) - genLen + 1):
        if data[i] == '1':
            for j in range(genLen):
                data[i+j] = '0' if data[i+j] == generator[j] else '1'

    return ''.join(data)


generator = input("Enter the generation polynomial:\n")
genLen = len(generator)

print("Generator polynomial is CRC-CCITT:", generator)

message = input("Enter the message:\n")
msgLen = len(message)

# Append zeros
temp = message + '0' * (genLen - 1)

print("\nMessage polynomial appended with zeros:")
print(temp)

# CRC division
temp = crcDivision(temp, generator)

# Extract checksum
checksum = temp[msgLen:]

print("Checksum (remainder):")
print(checksum)

# Append checksum
transmitted = message + checksum

print("\nMessage with checksum appended:")
print(transmitted)

# Receive message
received = input("Enter the received message:\n")

# CRC checking
temp = crcDivision(received, generator)

remainder = temp[-(genLen-1):]

if '1' not in remainder:
    print("Received polynomial is error-free")
else:
    print("Error detected in received polynomial")
