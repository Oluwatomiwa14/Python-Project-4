import colorama
from colorama import Fore
colorama.init(autoreset=True)
fileCount = 0
fileSize = None  # Using None as a placeholder for an uninitialized variable

# Using the shorthand operator, increment fileCount
fileCount += 1

# Assign 1000 to fileSize
fileSize = 1000

# Display the message with colored variables
print(f"The number of files is {Fore.RED}{fileCount}{Fore.RESET}, "
      f"the file size is [{Fore.RED}{fileSize}{Fore.RESET}].")
