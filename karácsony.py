import sys

MOD = 10**9 + 7

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])

    if n == 0:
        print(1)
        return
    if n == 1:
        print(0)
        return

    d_prev2 = 1
    d_prev1 = 0

    for k in range(2, n + 1):
        d_curr = (k - 1) * ((d_prev1 + d_prev2) % MOD) % MOD
        d_prev2, d_prev1 = d_prev1, d_curr

    print(d_prev1 % MOD)

if __name__ == "__main__":
    main()