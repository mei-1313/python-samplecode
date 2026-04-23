#ソケット通信
import socket

def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    address = ("localhost", 50005)
    message = "こんにちは! お元気ですか?"
    client_socket.sendto(message.encode(), address)

    message = "終了"
    client_socket.sendto(message.encode(), address)

    client_socket.close()
    return(0)


main()
