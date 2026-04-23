#Biopython
from Bio import SeqIO
import gzip

# ---- Config ----

FILE_NAME = "pdb_seqres.txt.gz"
PRINT_NUM = 5


def main():
    fname = FILE_NAME

    f = gzip.open(fname, mode="rt")

    i = 0
    for record in SeqIO.parse(f, "fasta"):
        id_part = record.id
        desc_part = record.description
        seq = record.seq

        print("id: %s" % (id_part))
        print("desc: %s" % (desc_part))
        print("seq: %s" % (seq))

        i += 1
        if ( PRINT_NUM<=i ):
            break

    f.close()

    return(0)


main()

'''

【ポイント】
- .gzファイルは[こちら](https://files.wwpdb.org/pub/pdb/derived_data/pdb_seqres.txt.gz)からダウンロード
- .gzファイルの読み込みは通常のopen()ではなく[gzip.open()](https://python.hisakatano.com/?page=column&no=107)を使う。
- c-0, c-1のようにwithを使ってもいいが、インデントが深くなり可読性が悪くなることがある。今回のようにopen()/close()を使うとインデントが深くならないという利点があるが、close()を忘れないようにしないといけない。
- 今回は出力が延々と続くので、5件で切っている。

'''
