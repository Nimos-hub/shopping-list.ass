file_name="Shopping_list.txt"
file_name= open("Shopping_list.txt","w")
file_name.write("Avocado.\n")
file_name.write("Onions.\n")
file_name.write("Tomatoes.\n")
file_name.write("Pasely.\n")
file_name.close()

file_name= open("Shopping_list.txt","r")
content= file_name.read()
print(content)
file_name.close()


file_name= open("Shopping_list.txt","a")
file_name.write("Salt.\n")
file_name.write("Black pepper.\n")
file_name.write("Vineger.\n")
file_name.close()





