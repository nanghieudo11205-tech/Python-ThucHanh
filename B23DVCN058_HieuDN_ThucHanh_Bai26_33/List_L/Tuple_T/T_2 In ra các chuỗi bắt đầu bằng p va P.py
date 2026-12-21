# Bài tập 2: In ra các chuỗi bắt đầu bằng chữ 'p' hoặc 'P'

list_strings = ['python', 'programming', 'language', 'Python', 'most']

result = [s for s in list_strings if s.startswith('p') or s.startswith('P')]

print(result)
