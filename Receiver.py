from scapy.all import IP, ICMP, Raw, sniff

def show_packet(packet):
    
    if packet[IP].src != "Your Receiver IP address here": # replace the IP address of the receiver computer here

        if ICMP in packet:

            if packet[ICMP].type == 8:

                if Raw in packet:

                    payload = packet[Raw].load

                    if payload[:4] == b"SOTN":

                        message = payload[4:].decode("ascii")

                        print("You Received: ", message, "\n")


print("~~~ SOTN ICMP Receiver ~~~")
print("Listening for incoming messages...\n")
        # replace your network interface name here
sniff(iface="Your Network InterFace name here", filter="icmp", prn=show_packet)
