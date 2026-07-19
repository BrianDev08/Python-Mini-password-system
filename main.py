log=False
for i in range(3):
    pas=input("Enter your Password: ")
    if pas=="python123":
      log = True
      print("Access granted")
      break
if not log:
    print("Account Locked")













