nums = [4, 5, 3, -7, 1, 2]

max_product = ["-inf"]
for i in nums:
    product = 1
    for j in nums:
        product *= j
        max_product = max(max_product, product)
        print(max_product)