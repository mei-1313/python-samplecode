#ソケット通信
import socket
import time
  
  
def send_command(sock, addr, cmd):
    sock.sendto(cmd.encode(), addr)
    (res, _) = sock.recvfrom(1024)
    res = res.decode()
    time.sleep(1) 
    return(res)
 
 
def main():
    addr = ("localhost", 50007)
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
 
    cmd_list = [ 
        "command",
        "takeoff",
        "cw 30",
        "forward 100",
        "ccw 60",
        "forward 100",
        "land"
    ]   
 
    for cmd in cmd_list:
        res = send_command(client_socket, addr, cmd)
        if ( res!="ok" ):
            print("Error")
            break
 
    client_socket.close()
    return(0)
 
 
main()

'''
- k-3とは異なるサーバ側ファイル[サーバ側ファイル](https://python.hisakatano.com/data/drone_sim_ex2.py)をダウンロードして実行しておくこと。画面上の小さい赤点は正面を表している。
- cwは時計回り、ccwは反時計回りを指す。"cw 30"で30度時計回りに回転する。
- 実際のドローンの制御では三角関数の知識が多少必要となる。
'''

