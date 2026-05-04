def chatbot():
    print("hello! welcome to our store")
    print("type:Bye to exit!")

    while True:
        user=input("You:").lower()
        
        if user== "Bye":
            print("Chatbot:hello How can i help you")
            break

        elif "hello" in user or "hii" in user:
            print("Chatbot:hello How can i help you")

        elif "price" in user:
            print("chatbot:enter product name")    

        else:
            print("Chatbot:Sorry I didnt undrestand try again!")

chatbot()



      
    
