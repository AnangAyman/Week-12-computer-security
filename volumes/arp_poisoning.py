from scapy.all import *

#### FILL IN ####
IP_A = ''
IP_B = ''
MAC_M = '' 

#################

e = Ether()
arp = ARP()

### Send to A ###
#### FILL IN ####
e.src =          # MAC src
e.dst = 'ff:ff:ff:ff:ff:ff'

arp.psrc =		 # IP src
arp.hwsrc =		 # MAC src
arp.pdst =		 # IP dst  

#################

arp.op = 1
frame1 = e/arp


### Send to B ###
#### FILL IN ####
e.src =			 # MAC src
e.dst = 'ff:ff:ff:ff:ff:ff'

arp.psrc =		 # IP src
arp.hwsrc =		 # MAC src
arp.pdst =		 # IP dst

#################

arp.op = 1
frame2 = e/arp

sendp(frame1)
sendp(frame2)
