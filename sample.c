// #include <stdio.h>


int main() {
    unsigned int input1 = 4;
    unsigned int input2 = 3;

    // Use addi for immediate adds; placeholders map to inputs only.
    asm(
        "theta %0, %1, 5"
        :
        : "r"(input1), "r"(input1)
        :
    );

    return 0;
}
