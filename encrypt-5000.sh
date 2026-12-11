#!/bin/bash
./encryption test_5000mb.bin test_5000mb.bin-encrypted > "5000mbBinThreads=${OMP_NUM_THREADS}.txt"
./encryption test_10000mb.bin test_10000mb.bin-encrypted > "10000mbBinThreads=${OMP_NUM_THREADS}.txt"
