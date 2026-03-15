#!/usr/bin/env python3
import sys
import csv

for line in sys.stdin:
    try:
        line = line.strip()
        if not line:
            continue
        row = next(csv.reader([line]))
        attack_type = row[41].strip().lower()
        # Group into categories
        if attack_type == 'normal':
            category = 'normal'
        elif attack_type in ['neptune','smurf','pod','teardrop','land',
                              'back','apache2','udpstorm','processtable','mailbomb']:
            category = 'DoS_Attack'
        elif attack_type in ['satan','ipsweep','nmap','portsweep','mscan','saint']:
            category = 'Probe_Attack'
        elif attack_type in ['guess_passwd','ftp_write','imap','phf','multihop',
                              'warezmaster','warezclient','spy','xlock','xsnoop',
                              'snmpguess','snmpgetattack','httptunnel','sendmail','named']:
            category = 'R2L_Attack'
        elif attack_type in ['buffer_overflow','loadmodule','rootkit','perl',
                              'sqlattack','xterm','ps']:
            category = 'U2R_Attack'
        else:
            category = attack_type
        print(f"{category}\t1")
    except:
        continue