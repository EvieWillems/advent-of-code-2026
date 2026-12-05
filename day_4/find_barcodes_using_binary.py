from barcodes_raw import barcodes_raw


test_barcode_raw = '''rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'''


def compare_bits_vertically(snips):

    for pos in range(len(snips[0])):
        comparison = snips[0][pos]
        test = snips[0][pos]
        for snip in snips:
            test = test | snip[pos]
            if comparison == 0: comparison = snip[pos]
        if comparison != test: return False
    return True


def calculate_minimum_instructions_using_binary(barcode_raw):
        
    barcode_binary = list(map(lambda c: ['?','r','o','y','g','b','v'].index(c), ''.join([b for b in barcode_raw.split('\n')])))
    print(barcode_binary)

    for l in range(1,len(barcode_binary)+1):
        barcode_comparison = barcode_binary+[0 for x in range(l-(len(barcode_binary)%l))]
        snips = [[barcode_comparison[(x*l)+s] for s in range(l)] for x in range(int(len(barcode_comparison)/l))]
        print(snips)

        if compare_bits_vertically(snips): return l



print(calculate_minimum_instructions_using_binary(barcodes_raw))