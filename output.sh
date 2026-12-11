This runs a script in the current directory via the queue system
This script lets the job use multiple processors on the same node.
Report problems and post questions to the HPC staff (hpc@asc.edu)
 
 
[7mChoose a batch job queue:[27m
 
Queue                     Wall Time      Mem  # Cores
------------------------ ---------- -------- --------
express                     4:00:00     16gb      1-4
small                      60:00:00      4gb      1-8
medium                    150:00:00     16gb     1-16
large                     360:00:00    120gb    1-128
bigmem                    360:00:00  130-500gb   1-32
benchmark                  24:00:00    490gb    1-128
class                      12:00:00     64gb     1-60
 
[31mYour job will have a shorter wait time if your memory request is
[31mreasonable (about 20% more than needed), and your time request is
[31mreasonable (about 50% more than needed).
[31mFind this out by running 'jobinfo -j JOB_NUMBER' for a correctly
[31mcompleted job.(B[0m
 
 
 
 

Enter a name for your job (default: runshSCRIPT)
Run on;  icelake, milan, genoa (default: asax)
 
============================================================
=====         Summary of your script     job           =====
============================================================
  The script file is: run.sh
  The time limit is 01:00:00 HH:MM:SS.
  The memory limit is: 1gb
  The job will start running after: 202612051951.46
  Job Name: runshSCRIPT
  Queue: -q class -W group_list=classq
  Constraints: 
  Queue submit command:
qsub -q class -W group_list=classq -j oe -N runshSCRIPT -a 202612051951.46 -r n -M anw0044@uah.edu -l walltime=01:00:00 -l select=ncpus=1:mem=1000mb 

132559.asax-pbs1
