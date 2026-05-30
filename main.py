# # Bài 17 – Tính giai thừa n
# # Input:
# # 5
# # Output:
# # 120
# # Công thức: n! = 1×2×…×n

# def tinhgiaithua(n):
#     ketqua = 1
#     for i in range(1, n+1):
#         ketqua*=i



# Bài 18 – Tính tổng các số chia hết cho 2 hoặc 3 ≤ n
# Input:
# 10
# Output:
# 42
# Công thức: 2+3+4+6+8+9+10=42
# def tinhtongsochiahetcho2va3(n):
#     tong=0
#     for i in range(1, n+1):
#         if i%2==0 or i%3==0:
#             tong += i
#             return tong
  
#     print(tinhtongsochiahetcho2va3(10))