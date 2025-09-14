from ppci.api import c_to_ir, ir_to_assembly, get_arch
from ppci.cli.link import create_platform_executable
from ppci.api import cc

def main():
    with open("sample.c", "r") as f:
        # Choose target architecture
        march = get_arch("riscv")

        # Compile C to IR
        ir_module = c_to_ir(f, march)
        asm_text = ir_to_assembly([ir_module], march)
        print(asm_text, end="")






if __name__ == "__main__":
    main()
