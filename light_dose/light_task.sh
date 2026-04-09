#!/bin/bash
mkdir rover_mission
cd rover_mission
touch log1.txt log2.txt log3.txt
mv log1.txt mission_log.txt
find . -name "*.log"
cat mission_log.txt
grep "ERROR" mission_log.txt
wc -l mission_log.txt
date
top
# shutdown +10
