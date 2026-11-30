# project name
name mosfet2
# execution graph
job 2 -d "1"  -post { extract_vars "$nodedir" n2_des.out 2 }  -o n2_des "sdevice pp2_des.cmd"
job 1   -post { extract_vars "$nodedir" n1_dvs.out 1 }  -o n1_dvs "sde -e -l n1_dvs.cmd"
check MOSBULK_dvs.cmd 1788784693
check BRK_des.cmd 1788789762
check global_tooldb 1697803711
check gtree.dat 1788784769
# included files
