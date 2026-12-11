#!/bin/bash
g++ encryption.cpp -o encryption -fopenmp -std=c++11 -Ofast
g++ encryptionSerial.cpp -o encryptionSerial -fopenmp -std=c++11 -Ofast
mkdir omp serial
echo -e "class\n1\n01:00:00\n24gb\n\n"$constraint"\n" | run_script encryptSerial.sh > encryptSerial.txt
echo -e "class\n1\n01:00:00\n24gb\n\n"$constraint"\n" | run_script_omp encryptOMP.sh > output.txt
echo -e "class\n2\n01:00:00\n24gb\n\n"$constraint"\n" | run_script_omp encryptOMP.sh > encrypt_2.txt
echo -e "class\n3\n01:00:00\n24gb\n\n"$constraint"\n" | run_script_omp encryptOMP.sh > encrypt_3.txt
echo -e "class\n5\n01:00:00\n24gb\n\n"$constraint"\n" | run_script_omp encryptOMP.sh > encrypt_5.txt
echo -e "class\n8\n01:00:00\n24gb\n\n"$constraint"\n" | run_script_omp encryptOMP.sh > encrypt_8.txt
echo -e "class\n16\n01:00:00\n24gb\n\n"$constraint"\n" | run_script_omp encryptOMP.sh > encrypt_16.txt