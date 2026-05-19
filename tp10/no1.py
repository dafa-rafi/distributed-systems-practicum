import threading

def is_prima(x):
    if x < 2:
        return False
    for i in range(2, int(x/2) + 1):
        if x % i == 0:
            return False
    return True

def jumlah_prima(awal, akhir, hasil):
    jumlah = 0
    for i in range(awal, akhir + 1):
        if is_prima(i):
            jumlah += 1
    hasil.append(jumlah)

def main():
    n = 20000
    m = 99999
    jml_thread = 2

    interval = (m - n + 1) // jml_thread
    ranges = [(i, i + interval - 1) for i in range(n, m + 1, interval)]
    hasil = []
    threads = []
    for i in range(jml_thread):
        thread = threading.Thread(target=jumlah_prima, args=(ranges[i][0], ranges[i][1], hasil))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    total_prima = sum(hasil)

    print("banyaknya bilangan prima yang terdapat pada rentang", n, "dan", m, "adalah", total_prima)

if __name__ == "__main__":
    main()
