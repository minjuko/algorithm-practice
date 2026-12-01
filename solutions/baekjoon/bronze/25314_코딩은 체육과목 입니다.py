# 코딩은 체육과목 입니다
# n=4 -> long int
# n==8 -> long long int (long 하나당 4바이트)

n = int(input())
print("long " * (n//4) + "int")