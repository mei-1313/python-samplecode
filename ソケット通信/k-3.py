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
        "forward 100",
        "right 100",
        "back 100",
        "left 100",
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
- サンプルコードの実行時には、[サーバ側ファイル](https://python.hisakatano.com/data/drone_sim_ex.py)をダウンロードして実行しておくこと。pip install pygame が必要。
- [サーバ側ファイル](https://python.hisakatano.com/data/drone_sim_ex.py)は、実際のドローンに近い命令形態で動作するシミュレータ。着陸状態のとき赤色、離陸状態のとき緑色となる。
- "command"を送ることで、「今から通信をはじめるよ」という合図になる。
- "takeoff"で離陸、"land"で着陸する。方向+数値(cm)で、その方向に動く。(例: "forward 100", "left 50", "back 90")
- 離陸状態でなければ動作しないので注意!
- コマンド一覧の例は[PythonでTelloドローンを操作する](https://qiita.com/yhotta240/items/2a6c6951299c049e1c2b)を参照。
- いろいろとコマンドを変えてみよう! (このシミュレーションはcw, up, downは対応していないので注意)
'''
