a,b,x,y,u,v = map(int,input('Nhập vào a,b,x,y,u,v: ').split())
if a < 0 or b < 0 or x < 0 or y < 0 or u < 0 or v < 0 or y > x:
    print('a,b,x,y,u,v không thỏa mãn yêu cầu bài toán!')
soTien = a*(x-y)+u*(x-y)+ b*y + v*y
print('số tiền cần chuẩn bị là', soTien)
