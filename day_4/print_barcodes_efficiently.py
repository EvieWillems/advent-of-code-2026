

from barcodes_raw import barcodes_raw


test_barcodes_raw = '''rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'''


test_barcodes = [[c for c in b] for b in test_barcodes_raw.split('\n')]

barcodes = [[c for c in b] for b in barcodes_raw.split('\n')]

giant_barcode = []

for b in barcodes:
    giant_barcode = [*giant_barcode,*b]

giant_barcode = [giant_barcode]

print(giant_barcode)


def calculate_minimum_instructions(barcode):
    for l in range(1,len(barcode)+1):
        
        test_list = ['?' for x in range(l)]
        barcode_comparison = barcode+['?' for x in range(l-(len(barcode)%l))]
        # print(l-(len(barcode)%l))
        # print(test_list)
        print(barcode_comparison)
        snips = [[barcode_comparison[(x*l)+s] for s in range(l)] for x in range(int(len(barcode_comparison)/l))]
        print(snips)
        candidate_match = True
        for snip in snips:
            if candidate_match:
                for c in range(len(snip)):
                    if test_list[c] != '?' and snip[c] != '?' and test_list[c] != snip[c]:
                        candidate_match = False
                        break
                    else:
                        if snip[c] != '?': test_list[c] = snip[c]
                        print(test_list)
            else:
                break
        if candidate_match:
            print(l)
            return l
    


def count_total_instructions(barcodes):
    total_instructions = 0
    for b in barcodes:
        total_instructions += calculate_minimum_instructions(b)
    return total_instructions


# print(count_total_instructions(giant_barcode))