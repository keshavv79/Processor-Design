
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

memory = [6,3,4,1]

memory1 = []
for i in range(len(memory)):
    memory1.append(0)

opcode = {"000000": ["move", "sub", "slt"],"001000": ["addi"],"000010": ["j"],"000100": ["beq"],"100011": ["lw"],"101011":["sw"],"001001":["li"],"000101":["bne"], "011100":["mul"]}

functs_r = {"101010" : "slt" ,"100010" : "sub", "100001" : "move", "011100" : "mul"}  

binary_register = {"00000": "$0", "01000": "$t0", "01001": "$t1", "01010": "$t2", "01011": "$t3", "01100": "$t4",
    "01101": "$t5", "01110": "$t6", "01111": "$t7", "10000": "$s0", "10001": "$s1", "10010": "$s2",
    "10011": "$s3", "10100": "$s4", "10101": "$s5","10110": "$s6","10111": "$s7", "00001": "$at"}

registers = {"$0" : 0,"$t0" : 0,"$t1" : len(memory),"$t2" : [memory,0,0],"$t3" : [memory1,0,0],"$t4" :0,"$t5" : 0,"$t6" : 0,"$t7" : 0,
             "$s0" : 0,"$s1" : 0,"$s2" : 0,"$s3" : 0,"$s4" : 0,"$s5" : 0,"$s6" : 0,"$s7" : 0}

with open('code_1.txt', 'r') as file:
    content = file.read()
instruction = []
line = content.splitlines() #list by splitting text line by line
for j in line:
    inst = j.split(" ")
    instruction.append(inst[1])
IFArray=[]
i = 0   # i control which instruction youre on
lenInstr = len(instruction)
dum1 = 0 #dum1 controls the clock

IF_check = ""
IDdic = []
EXdic = []
MEMdic = []
WBdic = [] 

ii = 0
whatToDo = []

flag = 0
flag1 = 0
flag_skip = 0

reg_in_use = []

def pop_pop(b):
    
    for c in range(len(reg_in_use)):
        
        if reg_in_use[c] == b:
            reg_in_use.pop(c)
            return

def IF(dum,dum1):
    
    if dum >= len(instruction):
        return
    
    IDdic.append([instruction[dum],dum1]) 
    
def ID(instruct):

    ops = 0
    rs_temp = 0
    rt_temp = 0
    rd_temp = 0
    imme_temp = 0
    shf_temp = 0
    funct_temp = 0
    temp_ins = [] 
 
    if instruct[0][0:6] == '000000':
        
        op = instruct[0][0:6]
        rs = instruct[0][6:11]
        rt = instruct[0][11:16]
        rd = instruct[0][16:21]
        shift = instruct[0][21:26]
        funct = instruct[0][26:32]
        
        if functs_r[funct] == "slt":
            
            ops = "slt"
            rs_temp = binary_register[rs]
            rt_temp = binary_register[rt]
            rd_temp = binary_register[rd] 
            
            for a in reg_in_use:
                if a == rs_temp or a == rt_temp:
                    
                    return
                
            temp_ins.append(ops)
            temp_ins.append(rs_temp)
            temp_ins.append(rt_temp)
            temp_ins.append(rd_temp)
            
        elif functs_r[funct] == "move":
            
            ops = "move"
            rt_temp = binary_register[rt]
            rd_temp = binary_register[rd]
            
            for a in reg_in_use:
                if a == rt_temp:
                    
                    return
                
            temp_ins.append(ops)
            temp_ins.append(rt_temp)
            temp_ins.append(rd_temp)
        
        elif functs_r[funct] == "sub":
            
            
            
            ops = "sub"
            rs_temp = registers[binary_register[rs]]
            rt_temp = registers[binary_register[rt]]
            rd_temp = binary_register[rd]
            
            for a in reg_in_use:
                if a == rs_temp or a == rt_temp:
                    
                    
                    return
                
            temp_ins.append(ops)
            temp_ins.append(rs_temp)
            temp_ins.append(rt_temp)
            temp_ins.append(rd_temp)
            
    else:

        op = instruct[0][0:6]
        rs = instruct[0][6:11]
        rt = instruct[0][11:16]
        imme = instruct[0][16:32]
        
        if opcode[op][0] == "li":           # opcode imme dest(rt)
            ops = "li"
            rt_temp = binary_register[rt]
            imme_temp = imme
            temp_ins.append(ops)
            temp_ins.append(imme_temp)
            temp_ins.append(rt_temp)
            
        elif opcode[op][0] == "beq":        # opcode imme source(rs) dest(rt)
            
            ops = "beq"
            rs_temp = binary_register[rs]
            rt_temp = binary_register[rt]
            imme_temp = imme
            
            for a in reg_in_use:
                if a == rs_temp or a == rt_temp:
                    
                    return
                
            temp_ins.append(ops)
            temp_ins.append(imme_temp)
            temp_ins.append(rs_temp)
            temp_ins.append(rt_temp)
        
        elif opcode[op][0] == "lw":             # opcode imme source(rs) dest(rt)
            
            ops = "lw"
            rs_temp = binary_register[rs]
            rt_temp = binary_register[rt]
            imme_temp = imme
            
            for a in reg_in_use:
                if a == rs_temp:
                    
                    return
                
            temp_ins.append(ops)
            temp_ins.append(imme_temp)
            temp_ins.append(rs_temp)
            temp_ins.append(rt_temp)
            
        elif opcode[op][0] == "sw":             # opcode imme source(rt)  dest(rs)
            
            ops = "sw"
            rs_temp = binary_register[rs]
            rt_temp = binary_register[rt]
            imme_temp = imme
            for a in reg_in_use:
                if a == rs_temp or a == rt_temp:
                    
                    return
                
            temp_ins.append(ops)
            temp_ins.append(imme_temp)
            temp_ins.append(rt_temp)
            temp_ins.append(rs_temp)
            
        elif opcode[op][0] == "addi":           # opcode imme source(rs) dest(rt) 
            
            ops = "addi"
            rs_temp = binary_register[rs]
            rt_temp = binary_register[rt]
            imme_temp = imme
            
            for a in reg_in_use:
                if a == rs_temp:
                    
                    return
            
            temp_ins.append(ops)
            temp_ins.append(imme_temp)
            temp_ins.append(rs_temp)
            temp_ins.append(rt_temp)
        
        elif opcode[op][0] == "bne":        # opcode imme source dest
            
            
            ops = "bne"
            rs_temp = binary_register[rs]
            rt_temp = binary_register[rt]
            imme_temp = imme
            
            for a in reg_in_use:
                if a == rs_temp or a == rt_temp:
                    
                    return
                
            temp_ins.append(ops)
            temp_ins.append(imme_temp)
            temp_ins.append(rs_temp)
            temp_ins.append(rt_temp)
            #temp_ins.append(imme_temp)
        
        elif opcode[op][0] == "mul":            # opcode source1(rs) source2(rt) dest(imme_temp)
            
            
            
            ops = ("mul")
            ims = imme[0:5]
            imme_temp = binary_register[ims]
            rs_temp = binary_register[rs]
            rt_temp = binary_register[rt]
            
            for a in reg_in_use:
                if a == rs_temp or a == rt_temp:
                    
                    return
                
            temp_ins.append(ops)
            temp_ins.append(rs_temp)
            temp_ins.append(rt_temp)
            temp_ins.append(imme_temp)
            
    EXdic.append([temp_ins,instruct[1]])
    IDdic.pop(0)
        
            
        
def EX(instruct):
    global i,IF_check
    temp_ins = []
    if instruct[0][0] == "slt":
        val = 0
        if registers[instruct[0][1]] < registers[instruct[0][2]]:     # ops value dest
            value = 1 
        else:
            value = 0
        temp_ins.append("slt")
        temp_ins.append(value)
        temp_ins.append(instruct[0][3])
        reg_in_use.append(temp_ins[len(temp_ins)-1])
        
    elif instruct[0][0] == "move":                                 # ops value1(updated index) value2(new array) source dest
        value1=0
        value2=0
        if type(registers[instruct[0][1]]) is list:
            value1 = registers[instruct[0][1]][2]
            value2 = registers[instruct[0][1]]
        else:
            registers[instruct[0][2]] = registers[instruct[0][1]]
        temp_ins.append("move")
        temp_ins.append(value1)
        temp_ins.append(value2)
        temp_ins.append(instruct[0][1])
        temp_ins.append(instruct[0][2]) 
        reg_in_use.append(temp_ins[len(temp_ins)-1])
    
    elif instruct[0][0] == "sub":                  # ops value dest
        value = instruct[0][1] - instruct[0][2]
        temp_ins.append("sub")
        temp_ins.append(value)
        temp_ins.append(instruct[0][3])
        reg_in_use.append(temp_ins[len(temp_ins)-1])
        
    elif instruct[0][0] == "li":               # ops value dest
        value = int(instruct[0][1],2)
        temp_ins.append("li")
        temp_ins.append(value)
        temp_ins.append(instruct[0][2])
        reg_in_use.append(temp_ins[len(temp_ins)-1])
        
    elif instruct[0][0] == "beq":          # ops value 
        decimal_num = 0
        if registers[instruct[0][3]] == registers[instruct[0][2]]:
            
            if instruct[0][1][0] == '1':
                temp = twos_complement(instruct[0][1])
                decimal_num = -int(temp,2)
            
            else:
                decimal_num = int(instruct[0][1],2)
            temp_ins.append("beq")
            temp_ins.append(decimal_num)
            temp_ins.append(instruct[0][2])
            temp_ins.append(instruct[0][3])
        else:
            temp_ins.append("beq")
            temp_ins.append(0)
            temp_ins.append(instruct[0][2])
            temp_ins.append(instruct[0][3])
        
    elif instruct[0][0] == "lw":   
        destination = registers[instruct[0][2]][1] + (int(instruct[0][1],2)//4)
        temp_ins.append("lw")
        temp_ins.append(destination)
        temp_ins.append(instruct[0][2])  
        temp_ins.append(instruct[0][3]) 
        reg_in_use.append(temp_ins[len(temp_ins)-1])
    
    elif instruct[0][0] == "sw":
        destination = registers[instruct[0][3]][1] + (int(instruct[0][1],2)//4)
        temp_ins.append("sw")
        temp_ins.append(destination)
        temp_ins.append(instruct[0][2])
        temp_ins.append(instruct[0][3]) # ops imme source1 source2
        reg_in_use.append(temp_ins[len(temp_ins)-1])
        
        
    elif instruct[0][0] == "addi":
        decimal_num = 0
        value = 0
        if instruct[0][1][0] == '1':
            temp = twos_complement(instruct[0][1])
            decimal_num = -int(temp,2)
        else:
            decimal_num = int(instruct[0][1],2)
        
        if type(registers[instruct[0][3]]) is list:
            #registers[instruct[3]][1] = registers[instruct[2]] + decimal_num
            value = registers[instruct[0][2]][1] + decimal_num//4
            
        elif type(registers[instruct[0][3]]) is int:
            #registers[instruct[3]] = registers[instruct[2]] + decimal_num
            value = registers[instruct[0][2]] + decimal_num
        temp_ins.append("addi")
        temp_ins.append(value)
        temp_ins.append(instruct[0][3])        # ops value dest 
        reg_in_use.append(temp_ins[len(temp_ins)-1])   
        
    elif instruct[0][0] == "bne":
        decimal_num = 0
        if registers[instruct[0][3]] != registers[instruct[0][2]]:
            
            if instruct[0][1][0] == '1':
                temp = twos_complement(instruct[0][1])
                decimal_num = -int(temp,2)
            else:
                decimal_num = int(instruct[0][1],2)
            temp_ins.append("bne")
            temp_ins.append(decimal_num)
            temp_ins.append(instruct[0][2])
            temp_ins.append(instruct[0][3])
        else:
            temp_ins.append("bne")
            temp_ins.append(0)
            temp_ins.append(instruct[0][2])
            temp_ins.append(instruct[0][3])
            
    elif instruct[0][0] == "mul": 
        value = registers[instruct[0][1]] * registers[instruct[0][2]]
        temp_ins.append("mul")
        temp_ins.append(value)
        temp_ins.append(instruct[0][3])        # ops value dest
        reg_in_use.append(temp_ins[len(temp_ins)-1])
    
    MEMdic.append([temp_ins,instruct[1]])
    EXdic.pop(0)

def MEM(instruct):
    global i,IF_check
    global whatToDo,ex_ind,IDdic,EXdic
    temp_ins = []
    
    if instruct[0][0] == "sw":
        
        pop_pop(instruct[0][3])
        
        registers[instruct[0][3]][0][instruct[0][1]] = registers[instruct[0][2]]
        
    elif instruct[0][0] == "beq" or instruct[0][0] == "bne":
        if instruct[0][1] != 0:
            i = instruct[1] + instruct[0][1]
            times_exe = 0
            times_decode = 0
            temp_work_to_do_arr = ["skip_iter"]
            for check in whatToDo:
                if check == "Execute":
                    times_exe = times_exe + 1
                elif check == "Decode":
                    times_decode = times_decode + 1
                elif check == "WriteBack":
                    temp_work_to_do_arr.append(check)

            IDdic = []
            EXdic = []
            IF_check = "skip_iter"
            whatToDo = temp_work_to_do_arr
        
    temp_ins.append(instruct)
        
    WBdic.append(instruct)
    MEMdic.pop(0)
        
def WB(instruct):
    
    if instruct[0][0] == "slt":
        pop_pop(instruct[0][2])
        registers[instruct[0][2]] = instruct[0][1]
       
        
    elif instruct[0][0] == "move":
        pop_pop(instruct[0][4])
        registers[instruct[0][4]] = instruct[0][2]  
        registers[instruct[0][4]][1] = instruct[0][1]
        
    
    elif instruct[0][0] == "sub":
        pop_pop(instruct[0][2])
        registers[instruct[0][2]] = instruct[0][1]
        
    elif instruct[0][0] == "li":
        pop_pop(instruct[0][2])
        registers[instruct[0][2]] = instruct[0][1]
        
    elif instruct[0][0] == "lw":
        pop_pop(instruct[0][3])
        registers[instruct[0][3]] = registers[instruct[0][2]][0][instruct[0][1]]
        
    elif instruct[0][0] == "addi":
        pop_pop(instruct[0][2])
        if type(registers[instruct[0][2]]) is list:
            registers[instruct[0][2]][1] = instruct[0][1]
        else:
            registers[instruct[0][2]] = instruct[0][1]
        
    elif instruct[0][0] == "mul":
        pop_pop(instruct[0][2])
        registers[instruct[0][2]] = instruct[0][1]
    elif instruct[0][0] == "bne" or instruct[0][0] == "beq" or instruct[0][0] == "sw":
        pass
    WBdic.pop(0)
        
IF(i,i)
i = i + 1
clock = 2
while not (len(WBdic) == 0 and len(EXdic) == 0 and len(MEMdic) == 0 and len(IDdic) == 0):#and clock < 80:
    
    if len(WBdic)!= 0:
        WB(WBdic[0])
    
    if len(MEMdic)!= 0:
        MEM(MEMdic[0])

    if len(EXdic)!= 0:
        EX(EXdic[0])
        
    if len(IDdic)!= 0:
        ID(IDdic[0])  

    if i<len(instruction):
       
        if IF_check == "skip_iter":
            IF_check = ""
        else:
            IF(i,i)
        i=i+1
    
    clock = clock + 1
print(registers)   
print("The output is as follows: ")
print(registers["$s5"][0]) 

        
        
        
       