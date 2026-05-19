import threading

def faktorial(x):
    fact = 1
 
    for i in range(1, x+1):
        fact = fact * i
 
    print("Faktorial dari", x, "adalah : ", fact)
    

def main():
    bilangan = [15, 20]
    threads = []
    for bil in bilangan:
        thread = threading.Thread(target=faktorial, args=(bil,))
        threads.append(thread)
        thread.start()


    for thread in threads:
        thread.join()

if __name__ == "__main__":
    main()
