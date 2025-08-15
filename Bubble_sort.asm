#run in linux terminal by java -jar Mars4_5.jar nc filename.asm(take inputs from console)

#system calls by MARS simulator:
#http://courses.missouristate.edu/kenvollmar/mars/help/syscallhelp.html
.data
	next_line: .asciiz "\n"
	inp_statement: .asciiz "Enter No. of integers to be taken as input: "
	inp_int_statement: .asciiz "Enter starting address of inputs(in decimal format): "
	out_int_statement: .asciiz "Enter starting address of outputs (in decimal format): "
	enter_int: .asciiz "Enter the integer: "	
.text
#input: N= how many numbers to sort should be entered from terminal. 
#It is stored in $t1
jal print_inp_statement	
jal input_int 
move $t1,$t4			

#input: X=The Starting address of input numbers (each 32bits) should be entered from
# terminal in decimal format. It is stored in $t2
jal print_inp_int_statement
jal input_int
move $t2,$t4

#input:Y= The Starting address of output numbers(each 32bits) should be entered
# from terminal in decimal. It is stored in $t3
jal print_out_int_statement
jal input_int
move $t3,$t4 

#input: The numbers to be sorted are now entered from terminal.
# They are stored in memory array whose starting address is given by $t2
move $t8,$t2
move $s7,$zero	#i = 0
loop1:  beq $s7,$t1,loop1end
	jal print_enter_int
	jal input_int
	sw $t4,0($t2)
	addi $t2,$t2,4
      	addi $s7,$s7,1
        j loop1      
loop1end: move $t2,$t8       
#############################################################
#Do not change any code above this line
#Occupied registers $t1,$t2,$t3. Don't use them in your sort function.
#############################################################
#function: should be written by students(sorting function)
#The below function adds 10 to the numbers. You have to replace this with
#your code
# consider $t1 to be (n) i.e total nuber of numbers in the array
li $s0,0	# considering this to be a loop control variable for outer_loop (i)
li $s1,0	# considering this to be a loop control variable for inner_loop	(j)
move $t0,$t2	# copying the starting address of input number into register $t0
move $s5,$t3	# copying the starting address of output number into register $s5
li $s2,0	# consider this to be loop control variable for copy_elements
li $s3,0	# used for branching to different branches
copy_elements:	# this is a function used to copy all the elements into a new set of memory location
	beq $s2,$t1,outer_loop	# a bracnhing instruction which braches to outer_loop when the condition is true
	lw $s4,0($t0)		# loading numbers from $t0 to a regsiter $s4 $s4 <- $t0
	sw $s4,0($s5)		# storig numebr into the memory M[$s5+0] <- $s4 
	addi $t0,$t0,4		# incrementing the value of $t0 so that $t0 points to the next elment of the array
	addi $s5,$s5,4		# incrementing the value of $s5 so that $s5 points to the next element of the array where we are copying data
	addi $s2,$s2,1		# incrementing the value of loop control variable
	beq $s3,$0,copy_elements	# used to loop into copy_elements branch
outer_loop:	# from here the sorting algorithm starts(BUBBLE SORT) it is the outer loop of the sort function
	li $s1,0		# every time the inner_loop executes the loop control varible of the inner loop sets to 0
	move $s5,$t3		# similarly the pointer also points to the starting index of the array
inner_loop:	# inner loop of the sort function		
	lw $t4,0($s5)		# loading numbers from $s5 to a regsiter $t4 $t4 <- M[$s5+0]
	lw $t5,4($s5)		# loading numbers from $s5 to a regsiter $t5 $t5 <- M[$s5+4]
	slt $at,$t5,$t4		# comapring the two values as initalizing the value of $at accordingly i.e if value of $t5<$t4 then $at sets to 1 otherwise 0
	bne $at,$0,swap		# if the statement is satisfied then swapping the values
	addi $s1,$s1,1		# incrementing the value of loop control variable of inner loop
    	addi $s5,$s5,4		# incrementing the pointer to point to the next element
    	sub $t6,$t1,$s0		# as we know in bubble sort the inner loop iterate for n-i-1 times therefore initializing the value of t6 to ($t1-$s0)
    	addi $t6,$t6,-1		# initializing the value of $t6 to $t6-1
    	slt $at,$s1,$t6		# again comparing the value of $s1 to the condition required for inner_loop to loop $t6 i.e(j<n-i-1)
    	bne $at,$0,inner_loop	# braching if the consdiiton is satisfied
    	addi $s0,$s0,1		# increment the value of the loop control varible of outer_loop
    	addi $t7,$t1,-1		# as we know in bubble sort the outer loop iterate for n-1 times therefore initializing the value of $t7 to ($t1-1) 
    	slt $at,$s0,$t7		# again comparing the value of $s0 to the condition required for outer_loop to loop $t7 i.e(i<n-1)
    	bne $at,$0,outer_loop	# braching if the condition is satisfied
    	beq $s3,$0,endl		# branching to the end of the sort function
swap:		# used for swapping two numbers of the array in sorted order
	sw $t5, 0($s5)		# storig numebr into the memory M[$s5+0] <- $t4
    	sw $t4, 4($s5)		# storig numebr into the memory M[$s5+4] <- $t4 
    	addi $s1,$s1,1		# incrementing the value of loop control variable of inner loop
    	addi $s5,$s5,4		# incrementing the pointer to point to the next element
    	sub $t6,$t1,$s0		# as we know in bubble sort the inner loop iterate for n-i-1 times therefore initializing the value of t6 to ($t1-$s0)
    	addi $t6,$t6,-1		# initializing the value of $t6 to $t6-1
    	slt $at,$s1,$t6		# again comparing the value of $s1 to the condition required for inner_loop to loop $t6 i.e(j<n-i-1)
    	bne $at,$0,inner_loop	# braching if the consdiiton is satisfied
    	addi $s0,$s0,1		# increment the value of the loop control varible of outer_loop
    	addi $t7,$t1,-1		# as we know in bubble sort the outer loop iterate for n-1 times therefore initializing the value of $t7 to ($t1-1)
    	slt $at,$s0,$t7		# again comparing the value of $s0 to the condition required for outer_loop to loop $t7 i.e(i<n-1)
    	bne $at,$0,outer_loop	# braching if the condition is satisfied
    	beq $s3,$0,endl		# branching to the end of the sort function
endl: 	
#endfunction
#############################################################
#You need not change any code below this line

#print sorted numbers
move $s7,$zero	#i = 0
loop: beq $s7,$t1,end
      lw $t4,0($t3)
      jal print_int
      jal print_line
      addi $t3,$t3,4
      addi $s7,$s7,1
      j loop 
#end
end:  li $v0,10
      syscall
#input from command line(takes input and stores it in $t6)
input_int: li $v0,5
	   syscall
	   move $t4,$v0
	   jr $ra
#print integer(prints the value of $t6 )
print_int: li $v0,1	
	   move $a0,$t4
	   syscall
	   jr $ra
#print nextline
print_line:li $v0,4
	   la $a0,next_line
	   syscall
	   jr $ra

#print number of inputs statement
print_inp_statement: li $v0,4
		la $a0,inp_statement
		syscall 
		jr $ra
#print input address statement
print_inp_int_statement: li $v0,4
		la $a0,inp_int_statement
		syscall 
		jr $ra
#print output address statement
print_out_int_statement: li $v0,4
		la $a0,out_int_statement
		syscall 
		jr $ra
#print enter integer statement
print_enter_int: li $v0,4
		la $a0,enter_int
		syscall 
		jr $ra
