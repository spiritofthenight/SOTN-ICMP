from scapy.all import IP, ICMP, Raw, send

print("~~~ SOTN ICMP Transmitter ~~~")

while True:

    message = input("You Sent: ")

    if message == "EOF": # custom signal to terminate the transmitter
        break

    message = message.encode("ascii")

    payload = b"SOTN" + message
            # replace this with your Transmitter PC IP address e.g: 192.168.1.2
    packet = IP(dst="Replace this with your PC IP address") / ICMP(type=8) / Raw(load=payload)

    send(packet, verbose=0)

    print("Message sent!\n")
