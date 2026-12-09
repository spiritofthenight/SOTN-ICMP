
from scapy.all import IP, ICMP, Raw, sniff

def show_packet(packet):
    
    if packet[IP].src != "Your PC Ip address":

        if ICMP in packet:

            if packet[ICMP].type == 8:

                if Raw in packet:

                    payload = packet[Raw].load

                    if payload[:4] == b"SOTN":

                        message = payload[4:].decode("ascii")

                        print("You Received: ", message, "\n")


print("~~~ SOTN ICMP Receiver ~~~")
print("Listening for incoming messages...\n")

sniff(iface="Ethernet 2", filter="icmp", prn=show_packet)
