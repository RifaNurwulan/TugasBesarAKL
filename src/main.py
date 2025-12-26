from insertion_sort import *
from merge_sort import *
from data.data_uji import *

def hasil(nama_data, data):
    print "\nData awal (" + nama_data + ") :", data

    print "Insertion Sort Iteratif :", insertion_sort_iteratif(data)
    print "Insertion Sort Rekursif :", insertion_sort_rekursif(data)

    print "Merge Sort Rekursif     :", merge_sort_rekursif(data)
    print "Merge Sort Iteratif     :", merge_sort_iteratif(data)


hasil("Acak", data_acak)
hasil("Terurut", data_terurut)
hasil("Terbalik", data_terbalik)
