import copy
def twos_complement(binary_str):
    # Step 1: Invert (flip) all the bits
    inverted_str = ''.join('0' if bit == '1' else '1' for bit in binary_str)

    # Step 2: Add 1 to the inverted binary number
    carry = 1
    result = ''
    for bit in reversed(inverted_str):
        if bit == '0' and carry == 1:
            result = '1' + result
            carry = 0
        elif bit == '1' and carry == 1:
            result = '0' + result
        else:
            result = bit + result

    return result

with open('code_1.txt', 'r') as file:
    content = file.read()

opcode = {"000000": ["move", "sub", "slt"],"001000": ["addi"],"000010": ["j"],"000100": ["beq"],"100011": ["lw"],"101011":["sw"],"001001":["li"],"000101":["bne"], "011100":["mul"]}

functs_r = {"101010" : "slt" ,"100010" : "sub", "100001" : "move", "011100" : "mul"}  

binary_register = {"00000": "$0", "01000": "$t0", "01001": "$t1", "01010": "$t2", "01011": "$t3", "01100": "$t4",
    "01101": "$t5", "01110": "$t6", "01111": "$t7", "10000": "$s0", "10001": "$s1", "10010": "$s2",
    "10011": "$s3", "10100": "$s4", "10101": "$s5","10110": "$s6","10111": "$s7", "00001": "$at"}

instruction = []
line = content.splitlines() #list by splitting text line by line
for i in line:
    inst = i.split(" ")
    instruction.append(inst[1])

memory = [6,3,5,7,8]
memory1 = []
for i in range(len(memory)):
    memory1.append(0)

registers = {"$0" : 0,"$t0" : 0,"$t1" : len(memory),"$t2" : [memory,0,0],"$t3" : [memory1,0,0],"$t4" :0,"$t5" : 0,"$t6" : 0,"$t7" : 0,
             "$s0" : 0,"$s1" : 0,"$s2" : 0,"$s3" : 0,"$s4" : 0,"$s5" : 0,"$s6" : 0,"$s7" : 0}
i = 0
while(i<len(instruction)):
    if instruction[i][0:6] == '000000':
        op = instruction[i][0:6]
        rs = instruction[i][6:11]
        rt = instruction[i][11:16]
        rd = instruction[i][16:21]
        shift = instruction[i][21:26]
        funct = instruction[i][26:32]
        if functs_r[funct] == "slt":
            if registers[binary_register[rs]] < registers[binary_register[rt]]:
                registers[binary_register[rd]] = 1
            else:
                registers[binary_register[rd]] = 0 
            
        elif functs_r[funct] == "move": 
            if type(registers[binary_register[rt]]) is list:
                registers[binary_register[rt]][1] = registers[binary_register[rt]][2]
                registers[binary_register[rd]] = registers[binary_register[rt]]
            else:
                registers[binary_register[rd]] = registers[binary_register[rt]]
                
            
        elif functs_r[funct] == "sub":
            registers[binary_register[rd]] = registers[binary_register[rs]] - registers[binary_register[rt]]
            
             
    else:
        op = instruction[i][0:6]
        rs = instruction[i][6:11]
        rt = instruction[i][11:16]
        imme = instruction[i][16:32]
        if opcode[op][0] == "li":
            registers[binary_register[rt]] = int(imme,2) 
        elif opcode[op][0] == "beq":
            if registers[binary_register[rt]] == registers[binary_register[rs]]:
                if imme[0] == '1':
                    temp = twos_complement(imme)
                    decimal_num = -int(temp, 2)
                    i = i + decimal_num
                else:
                    decimal_num = int(imme, 2)
                    i = i + decimal_num
        elif opcode[op][0] == "lw":
            registers[binary_register[rt]] = registers[binary_register[rs]][0][registers[binary_register[rs]][1] + int(imme,2)//4]
        elif opcode[op][0] == "sw":
            registers[binary_register[rs]][0][registers[binary_register[rs]][1]+ int(imme,2)//4] = registers[binary_register[rt]]
        elif opcode[op][0] == "addi":
            decimal_num = 0
            if imme[0] == '1':
                temp = twos_complement(imme)
                decimal_num = -int(temp,2)
            else:
                decimal_num = int(imme,2)
            if type(registers[binary_register[rt]]) is list:
                registers[binary_register[rt]][1] = registers[binary_register[rs]][1] + (decimal_num//4)
            elif type(registers[binary_register[rt]]) is int:
                registers[binary_register[rt]] = registers[binary_register[rs]] + decimal_num
        elif opcode[op][0] == "bne":
            if registers[binary_register[rt]] != registers[binary_register[rs]]:
                if imme[0] == '1':
                    temp = twos_complement(imme)
                    decimal_num = -int(temp, 2)
                    i = i + decimal_num
                else:
                    decimal_num = int(imme, 2)
                    i = i + decimal_num    
        elif opcode[op][0] == "mul":
            rd_temp = imme[0:5]
            registers[binary_register[rd_temp]] = registers[binary_register[rs]] * registers[binary_register[rt]]  
    i = i+1
print(registers)
print()
print("The output is: ")
print(registers["$s5"][0])