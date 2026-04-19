# ------------ СОРТИРОВКА --------- ВСТАВКАМИ ----------- #

# lst = [3, 2, 7, 10, 9]
#
# for i in range(1, len(lst)):
#     key = lst[i]
#     j = i - 1
#     while j >= 0 and lst[j] > key:
#         lst[j+1] = lst[j]
#         j -= 1
#         lst[j+1] = key
#
# print(lst)

# ------------------------------------------------------ #

# ----------- СОРТИРОВКА -------- ШЕЛЛА ---------------- #

# lst = [3, 2, 7, 10, 9]
#
# n = len(lst)
# gap = n // 2
# while gap > 0:
#     for i in range(gap, n):
#         key = lst[i]
#         j = i
#         while j >= gap and lst[j-gap] > key:
#             lst[j] = lst[j-gap]
#             j -= gap
#         lst[j] = key
#     gap //= 2
#
# print(lst)

# --------------------------------------------------------- #

# --------------- СОРТИРОВКА ------- ВЫБОРОМ --------------------#
# --------- неэффективно для больших объемов данных не требует доп памяти --------------#

# lst = [3, 2, 7, 10, 9, 11, 3, 1]
# n = len(lst)
#
# for i in range(n - 1):
#     min_index = i
#     for j in range(i+1, n):
#         if lst[j] < lst[min_index]:
#             min_index = j
#     lst[i], lst[min_index] = lst[min_index], lst[i]
#
# print(lst)

# -------------------------------------------------------------- #

# ------------------ СОРТИРОВКА ----- СЛИЯНИЕМ -------------------------#
# -------- эффективен для больших объемов данных, но требует много памяти ---------- #
# -------------------- подойдет для связанных списков ------------------------------ #

# lst_to_sort = [3, 2, 7, 10, 9, 11, 3, 1, 10, 11, 0, 12, 3]
#
# def merge_sort(lst):
#     if len(lst) <= 1:
#         return lst
#     mid = len(lst) // 2
#     left = merge_sort(lst[:mid])
#     right = merge_sort(lst[mid:])
#     return merge(left, right)
#
# def merge(lst_left, lst_right):
#     merged = []
#     left_index = 0w
#     right_index = 0
#     while left_index < len(lst_left) and right_index < len(lst_right):
#         if lst_left[left_index] <= lst_right[right_index]:
#             merged.append(lst_left[left_index])
#             left_index += 1
#         else:
#             merged.append(lst_right[right_index])
#             right_index += 1
#
#     merged.extend(lst_left[left_index:])
#     merged.extend(lst_right[right_index:])
#     return merged
#
# print(merge_sort(lst_to_sort))

# ------------------------------------------------------------------------------- #
# ---------------- КАРМАННАЯ ----- СОРТИРОВКА --------------------------------------#
# -------------------- эффективная для равномерного распределенных значений -------- #
# --- подходит для внешней сортировки, может затрачивать много памяти ---------------#

lst = [78, 17, 42, 35, 91, 23, 56, 84, 12, 39]
min_val = min(lst)
max_val = max(lst)
range_val = max_val - min_val + 1
num_buckets = len(lst)
buckets = [[] for _ in range(num_buckets)]

for num in lst:
    normalized = (num - min_val) / range_val
    index = int(normalized * num_buckets)
    buckets[index].append(num)

for i_bucket in buckets:
    i_bucket.sort()

sorted_fin = []
for i_bucket in buckets:
    sorted_fin.extend(i_bucket)

print(sorted_fin)

# -------------------------------------------------------------------------------------- #