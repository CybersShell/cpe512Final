#!/bin/bash
./encryption test_500mb.bin test_500mb.bin-encrypted > "omp/500mbBinThreads=${OMP_NUM_THREADS}.txt"
sleep 1
./encryption test_5000mb.bin test_5000mb.bin-encrypted > "omp/5000mbBinThreads=${OMP_NUM_THREADS}.txt"
sleep 1
./encryption test_10000mb.bin test_10000mb.bin-encrypted > "omp/10000mbBinThreads=${OMP_NUM_THREADS}.txt"