#!/usr/bin/env python3
import time

def run_tcp_ip():
    print("=== TCP/IP NETWORK STACK SIMULATOR ===")
    print("[IP] Configuring interface: IP 192.168.41.41, Gateway 192.168.41.1, TTL=64")
    time.sleep(0.1)
    print("[TCP] Initiating 3-way handshake with 192.168.41.1:80...")
    print("[TCP] -> [SYN] Seq=1000, Ack=0 (SYN sent)")
    print("[TCP] <- [SYN-ACK] Seq=5000, Ack=1001 (SYN-ACK received)")
    print("[TCP] -> [ACK] Seq=1001, Ack=5001 (Connection ESTABLISHED)")
    print("[TCP] Transmitting payload over TCP socket: MOSFETQ OENEYE ISMS SECURE PIPELINE v41")
    print("[TCP] -> [FIN-ACK] Connection termination initiated.")
    print("[TCP] <- [ACK] Connection closed cleanly.")
    print("=== TCP/IP STACK SIMULATION COMPLETE ===")

if __name__ == "__main__":
    run_tcp_ip()
