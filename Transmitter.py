from scapy.all import IP, ICMP, Raw, send

print("~~~ SOTN ICMP Transmitter ~~~")

while True:

    message = input("You Sent: ")

    if message == "EOF":
        break

    message = message.encode("ascii")

    payload = b"SOTN" + message

    packet = IP(dst="192.168.1.3") / ICMP(type=8) / Raw(load=payload)

    send(packet, verbose=0)

    print("Message sent!\n")