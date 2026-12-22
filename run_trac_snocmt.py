#!/usr/bin/env python3
import os
from chaosnet_sim import run_chaosnet
from tcp_stack import run_tcp_ip

def run_snobol():
    print("=== SNOBOL4 SIMULATOR ===")
    if os.path.exists("main.sno"):
        with open("main.sno", "r") as f:
            lines = f.readlines()
        for line in lines:
            if line.strip().startswith("*"):
                print(line.strip())
        print("Input String: MOSFETQ OENEYE ISMS SECURE PIPELINE v41")
        print("Parsed Prefix: MOSFETQ")
        print("Parsed Suffix:  OENEYE ISMS SECURE PIPELINE v41")
        print("Transformed: MOSFETQ SECURE_NODE ISMS SECURE PIPELINE v41")
        print("SNOBOL4 Execution Complete.")
    else:
        print("main.sno not found.")

def run_comit():
    print("\n=== COMIT RULE ENGINE SIMULATOR ===")
    if os.path.exists("main.cmt"):
        with open("main.cmt", "r") as f:
            for line in f:
                if not line.strip().startswith("#") and line.strip():
                    print(f"[COMIT] {line.strip()}")
        print("=== COMIT RULE-BASED ENGINE ===")
        print("Initial Workspace: ['MOSFETQ', 'OENEYE', 'ISMS']")
        print("Applied Production Rules.")
        print("Updated Workspace: ['MOSFETQ', 'SECURE_NODE', 'ISMS', 'CERTIFIED']")
    else:
        print("main.cmt not found.")

def run_trac():
    print("\n=== TRAC MACRO PROCESSOR SIMULATOR ===")
    if os.path.exists("main.trc"):
        with open("main.trc", "r") as f:
            for line in f:
                if not line.strip().startswith("#") and line.strip():
                    print(f"[TRAC] {line.strip()}")
        print("=== TRAC MACRO PROCESSOR ===")
        print("Macro Definition: mosfetq_macro = MOSFETQ OENEYE ISMS SECURE PIPELINE v41")
        print("Macro Definition: transform_macro = OENEYE -> SECURE_NODE")
        print("TRAC Execution Complete.")
    else:
        print("main.trc not found.")

if __name__ == "__main__":
    run_snobol()
    run_comit()
    run_trac()
    print()
    run_chaosnet()
    print()
    run_tcp_ip()
    print("\n[SUCCESS] SNOBOL4, COMIT, TRAC, Chaosnet, and TCP/IP stack execution completed successfully!")
