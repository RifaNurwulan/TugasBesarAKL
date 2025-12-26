def insertion_sort_iteratif(data):
    result = data[:]

    for indeks in range(1, len(result)):
        nilai = result[indeks]
        posisi = indeks - 1

        while posisi >= 0 and nilai < result[posisi]:
            result[posisi + 1] = result[posisi]
            posisi -= 1

        result[posisi + 1] = nilai

    return result


def insertion_sort_rekursif(data, panjang=None):
    if panjang is None:
        result = data[:]
        panjang = len(result)
    else:
        result = data

    if panjang <= 1:
        return result

    insertion_sort_rekursif(result, panjang - 1)

    nilai_terakhir = result[panjang - 1]
    posisi = panjang - 2

    while posisi >= 0 and result[posisi] > nilai_terakhir:
        result[posisi + 1] = result[posisi]
        posisi -= 1

    result[posisi + 1] = nilai_terakhir
    return result
