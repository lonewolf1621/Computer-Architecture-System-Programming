# Palindrome check in MIPS (simplified example for demonstration)
# This code is illustrative and may require adjustment for a specific MIPS simulator.

.data
str:    .asciiz "level"
msg_yes: .asciiz "Palindrome\n"
msg_no:  .asciiz "Not palindrome\n"

.text
.globl main
main:
    la $t0, str        # start ptr
    la $t1, str        # end ptr finder
find_end:
    lb $t2, 0($t1)
    beqz $t2, end_found
    addi $t1, $t1, 1
    j find_end
end_found:
    addi $t1, $t1, -1   # point to last char

check_loop:
    bge $t0, $t1, is_pal
    lb $t2, 0($t0)
    lb $t3, 0($t1)
    bne $t2, $t3, not_pal
    addi $t0, $t0, 1
    addi $t1, $t1, -1
    j check_loop

is_pal:
    li $v0, 4
    la $a0, msg_yes
    syscall
    j exit

not_pal:
    li $v0, 4
    la $a0, msg_no
    syscall

exit:
    li $v0, 10
    syscall
