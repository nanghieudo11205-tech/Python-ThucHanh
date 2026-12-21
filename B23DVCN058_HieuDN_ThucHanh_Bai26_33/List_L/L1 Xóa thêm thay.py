
#Danh sach da cho
languages = ['C', 'C++', 'Java','JavaScript','PHP']
# Xoa phan tu cuoi cung cua danh sach
languages.pop(-1)
# Them gia tri vao vi tri 4 cua danh sach 
languages.insert(4, 'Hello')
# Thay doi gia tri cua phan tu thu nhat bang "Python"
languages[0] = 'Python'

# In danh sach
print(languages)