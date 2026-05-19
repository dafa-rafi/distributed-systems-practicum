import threading

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def count_primes_in_range(start, end, result):
    count = 0
    for num in range(start, end + 1):
        if is_prime(num):
            count += 1
    result.append(count)

def main():
    n = 1
    m = 16
    num_threads = 2  # Jumlah thread yang digunakan

    # Menghitung rentang untuk setiap thread secara sederhana
    interval = (m - n + 1) // num_threads
    ranges = [(i, i + interval - 1) for i in range(n, m + 1, interval)]

    # Menyiapkan list untuk menyimpan hasil dari setiap thread
    results = []

    # Membuat dan menjalankan thread
    threads = []
    for i in range(num_threads):
        thread = threading.Thread(target=count_primes_in_range, args=(ranges[i][0], ranges[i][1], results))
        threads.append(thread)
        thread.start()

    # Menunggu semua thread selesai
    for thread in threads:
        thread.join()

    # Mengumpulkan hasil dari setiap thread
    total_primes = sum(results)

    print(f'Banyaknya bilangan prima dalam rentang {n} hingga {m} adalah: {total_primes}')

if __name__ == "__main__":
    main()
