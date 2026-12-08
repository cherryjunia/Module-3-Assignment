# Module-3-Assignment
Generate and Compare File Hashes using Python

# Description
Command line application that generates, saves and compare file hashes.

# Imported Modules and Uses.

### hashlib:
      Generates Cryptographic hash Values.
### argparse:
      Supports Command Lind Argument.
### json:
      Stores and returns hash values in JSON format.
### from pathlib import Path
      Handles file paths and checks that a file exist

# How to use the Code.

### 1) Download the File Onto the PC.
      Download the file and make sure python is installed and accessible from the terminal using powershell.
      You can test that python is installed and working by running the command pip on the terminal and you should get a list of outputs telling you how to use it.
### 2) Running the Downloaded Python script in terminal.
      Open terminal and navigate to where the python script was saved.
      Use the command "py .\Assignment_3_File_Hashing.py -h" to get the help output showing positional and optional argument
      The --algorithm shows a list of valid algorithms to use for the hashing process.
<img width="1482" height="345" alt="image" src="https://github.com/user-attachments/assets/158761e9-bc22-49cd-9075-e8e78ec0ecb3" />

### How to save a hash
      py .\Assignment_3_File_Hashing.py "file_path" --save
      Example: py .\Assignment_3_File_Hashing.py "C:\Users\CHERRY JUNIA\Downloads\test project\index.html" --save   

### How to print a hash
      py .\Assignment_3_File_Hashing.py "file_path" --print
      Example: py .\Assignment_3_File_Hashing.py "C:\Users\CHERRY JUNIA\Downloads\test project\index.html" --print  

      NB: Printing the hash will not automatically save it use the --save argument to save the hash

### How to Compare a Hash
      py .\Assignment_3_File_Hashing.py "file_path" --compare
      Example: py .\Assignment_3_File_Hashing.py "C:\Users\CHERRY JUNIA\Downloads\test project\index.html" --compare

      NB. Only a previously saved Hash can be compared, if it does not exist in the json file you will get an error.

### How to Change the algorithm
      py .\Assignment_3_File_Hashing.py "file_path" --algorithm md5
      Example: py .\Assignment_3_File_Hashing.py "C:\Users\CHERRY JUNIA\Downloads\test project\index.html" --algorithm md5 

      NB: Changing the algorithm does not save the hash not does it update the saved hash, to save or update the json file use the argument --save

### How to change the algorithm and print
      py .\Assignment_3_File_Hashing.py "file_path" --algorithm md5 --print
      Example: py .\Assignment_3_File_Hashing.py "C:\Users\CHERRY JUNIA\Downloads\test project\index.html" --algorithm md5 --print

### How to change the algorithm and Save
      py .\Assignment_3_File_Hashing.py "file_path" --algorithm md5 --save
      Example: py .\Assignment_3_File_Hashing.py "C:\Users\CHERRY JUNIA\Downloads\test project\index.html" --algorithm md5 --save


### Reflection.

      This Project helped me understand structural programming, breaking the issue down into smaller chunks and solving each individually.
      Then finally putting everything together to get a complete working solution.
      One of the challenges was figuring how to split the code structure which i borrowed some ideas from AI and also combining everything together and including error handling.
      This project allowed me to implement what i have learned so far and helped improve my debugging skills.
      


