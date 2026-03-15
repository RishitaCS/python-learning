# Write a program to find out whether a given post is talking about “Harry” or not. 

name = "Harry"
post = input("Enter the post: ")
if(name.lower() in post.lower()):
    print("The post is about Harry")
else:
    print("The post is not about Harry")