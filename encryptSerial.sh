#!/bin/bash
./encryptionSerial test_500mb.bin test_500mb.bin-encrypted > "serial/500mbBinSerial.txt"
sleep 1
./encryptionSerial test_5000mb.bin test_5000mb.bin-encrypted > "serial/5000mbBinSerial.txt"
sleep 1
./encryptionSerial test_10000mb.bin test_10000mb.bin-encrypted > "serial/10000mbBinSerial.txt"