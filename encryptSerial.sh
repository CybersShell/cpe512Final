#!/bin/bash
./encryptionSerial test_500mb.bin test_500mb.bin-encrypted > "omp/500mbBinSerial.txt"
sleep 1
./encryptionSerial test_5000mb.bin test_5000mb.bin-encrypted > "omp/5000mbBinSerial.txt"
sleep 1
./encryptionSerial test_10000mb.bin test_10000mb.bin-encrypted > "omp/10000mbBinSerial.txt"