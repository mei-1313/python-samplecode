#ソケット通信
import socket
import time

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind(('localhost', 50005))

    print("ハガキ受付中...")

    start_time = time.time()
    end_time = start_time + 20
    while ( time.time()<end_time ):
        (data, address) = server_socket.recvfrom(1024)
        message = data.decode()
        print(f"【届いたハガキ】送り主: {address}")
        print(f"【内容】{message}")

        if ( message=="終了" ):
            break

    server_socket.close()
    return(0)


main()

'''
- ソケット通信とは、コンピュータ同士、もしくはコンピュータとロボットなどで通信する方法の一つ。
- このコードだけだとハガキを受け付けるだけで何も起こらない。このコードを実行しながら、k-2のコードも実行してみよう。
- 20秒間だけ通信を受け付けるようにしている。whileループは無限ループに陥りやすいので、このような防御装置が必要。
- [今更ながらソケット通信に入門する - Qiita](https://qiita.com/tomopiro/items/a83431671a41d9b6358f)
- TCPとUDPという通信方法があるが、このコードはUDPを採用している。
'''
