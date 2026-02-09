file_path="pythontask3_2.txt"
with open(file_path,'w+') as file:
   file.write("created a file ")
   file.seek(0)
   content=file.read()
   print(content)
