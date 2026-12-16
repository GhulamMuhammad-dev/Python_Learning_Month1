language="python"
print(language[0])

for i in range(len(language)):
    print(f"{language[i]} : {i}")

#string[start:stop:step]
print(language[1:4:2])

#Reverse String
print(language[::-1])

message = "  Welcome to Python Programming  "

message=message.upper()
message=message.lower()
message=message.strip()
words=message.split()
print(message)
print(words[-1])

words=", ".join(words)
print(words)

the_message="I love python"
the_new_message=the_message.replace("python","c++")
print(the_new_message)