def gabung(nil_left, nil_right):
    hasil = []
    left = 0
    right = 0

    while left < len(nil_left) and right < len(nil_right):
        if nil_left[left] <= nil_right[right]:
            hasil.append(nil_left[left])
            left += 1
        else:
            hasil.append(nil_right[right])
            right += 1

    hasil.extend(nil_left[left:])
    hasil.extend(nil_right[right:])
    return hasil


def merge_sort_rekursif(data):
    if len(data) <= 1:
        return data

    titik_tengah = len(data) // 2
    bag_left = merge_sort_rekursif(data[:titik_tengah])
    bag_right = merge_sort_rekursif(data[titik_tengah:])

    return gabung(bag_left, bag_right)


def merge_sort_iteratif(data):
    panjang = len(data)
    lebar = 1
    result = data[:]

    while lebar < panjang:
        for indeks in range(0, panjang, 2 * lebar):
            bag_left = result[indeks:indeks + lebar]
            bag_right = result[indeks + lebar:indeks + 2 * lebar]
            result[indeks:indeks + 2 * lebar] = gabung(bag_left, bag_right)
        lebar *= 2

    return result
