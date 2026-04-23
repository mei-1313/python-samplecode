#Biopython
from Bio import SeqIO

# ---- Config ----

#FILE_NAME = "https://www.uniprot.org/uniprot/P59082.fasta"
FILE_NAME = "P59082.fasta"


def main():
    fname = FILE_NAME
    with open(fname, mode="r") as f:
        for record in SeqIO.parse(f, "fasta"):
            id_part = record.id
            desc_part = record.description
            seq = record.seq

            print("id: %s" % (id_part))
            print("desc: %s" % (desc_part))
            print("seq: %s" % (seq))

    return(0)


main()

'''

【ポイント】
- pip install biopythonなどでライブラリのインストールが必要。
- FASTAファイルは[こちら](https://www.uniprot.org/uniprot/P59082.fasta)からダウンロード
- SeqIO.parse()だけでFASTAデータを便利に使うことができる。
- 取得したseqに対して文字列処理を行うのが一般。
- [参考サイト1](https://qiita.com/Ag_smith/items/94c4b97729b043fae0cb)

'''
