#  BÀI 1. TỔNG LỚN NHẤT CỦA DÃY CON LIÊN TIẾP  
# Mô tả:
# Cho một dãy số nguyên gồm N phần tử (có thể chứa số âm). Một dãy con liên tiếp là một đoạn các phần tử liên tiếp trong dãy ban đầu.
# Yêu cầu:
# Tìm tổng lớn nhất của một dãy con liên tiếp bất kỳ.
# Dữ liệu nhập (Input):
# Dòng 1: Số nguyên N (1 ≤ N ≤ 100000)
# Dòng 2: N số nguyên A₁, A₂, …, Aₙ (|Aᵢ| ≤ 10⁶)
# Kết quả (Output):
# Một số nguyên duy nhất là tổng lớn nhất tìm được
# Ví dụ:
# Input
# 5
#  -2 3 -1 4 -5 6  
# a = list(map(int,input(“Nhập danh sách: “).split())
# Output
# 6

# n=int(input())
# a = list(map(int,input("Nhập: ").split()))
# def tlncdclt(n):
#     tong=daycon=a[0] 
#     for i in range (1, len(a)): 
#         tong=max(a[i], tong+a[i])
#         daycon = max(daycon, tong)
#     return daycon
# ketqua=tlncdclt(a)
# print(ketqua)



#  BÀI 2. ĐẾM SỐ CẶP CÓ TỔNG BẰNG K
# Mô tả:
# Cho dãy N số nguyên và một số nguyên K.
# Yêu cầu:
# Đếm số cặp chỉ số (i, j) sao cho i < j và A[i] + A[j] = K.
# Input:
# Dòng 1: Hai số nguyên N, K
# Dòng 2: N số nguyên
# Output:
# Một số nguyên là số cặp thỏa mãn
# Ví dụ:
# Input
# 5 6
# 1 5 3 3 0 
# Output
# 2



# n, k = map(int, input().split())
# a = list(map(int, input().split()))
# dem = 0
# for i in range(n):
#     for j in range(i + 1, n):
#         if a[i] + a[j] == k:
#             dem += 1
# print(dem)



#  BÀI 3. TÌM PHẦN TỬ XUẤT HIỆN NHIỀU NHẤT
# Mô tả:
# Cho dãy N số nguyên.
# Yêu cầu:
# Tìm giá trị xuất hiện nhiều nhất trong dãy.
# Nếu có nhiều giá trị cùng số lần xuất hiện lớn nhất, in ra giá trị nhỏ nhất.
# Input:
# Dòng 1: Số nguyên N
# Dòng 2: N số nguyên
# Output:
# Giá trị thỏa mãn yêu cầu
# Ví dụ:
# Input
# 5
# 1 3 3 2 1 1
# Output
# 1


# n=int(input())
# a = list(map(int,input("Nhập danh sách: ").split()))
# def phantuxuathiennhieunhat(a):
#     demcaonhat = 0
#     kq = a[0]
#     for i in a:
#         dem = a.count(i)
#         if dem>demcaonhat or (dem == demcaonhat and i < kq):
#             demcaonhat = dem
#             kq = i
#     return kq
# ketqua = phantuxuathiennhieunhat(a)
# print(ketqua)



# BÀI 4. MA TRẬN ĐỐI XỨNG
# Mô tả:
# Một ma trận vuông được gọi là đối xứng nếu A[i][j] = A[j][i] với mọi i, j.
# Yêu cầu:
# Kiểm tra ma trận đã cho có phải ma trận đối xứng hay không.
# Input:
# Dòng 1: Số nguyên N (1 ≤ N ≤ 500)
# N dòng tiếp theo, mỗi dòng N số nguyên
# Output:
# In ra YES nếu ma trận đối xứng, ngược lại in NO
# Ví dụ:
# Input
# 3
# 1 2 3
# 2 4 5
# 3 5 6
# Output
# YES

# n=int(input())
# a=[]
# for i in range(n):
    
    
    
    
#  BÀI 6. KIỂM TRA SỐ HOÀN HẢO
# Mô tả:
# Một số được gọi là số hoàn hảo nếu tổng các ước dương của nó (không kể chính nó) bằng chính số đó.
# Yêu cầu:
# Kiểm tra số N có phải số hoàn hảo hay không.
# Input:
# Một số nguyên dương N (N ≤ 10⁹)
# Output:
# In YES nếu là số hoàn hảo, ngược lại in NO
# Ví dụ:
# Input
# 28


# Output
# YES

# n=int(input)