// #include <stdio.h>


int main() {
   unsigned int input1;
   unsigned int input2;
   asm(
        "addi %0, %1, 5"
        :
        : "r"(input1), "r"(input2)
        :
    );

    return input1;
}
