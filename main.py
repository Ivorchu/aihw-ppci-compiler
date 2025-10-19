from ppci.api import cc, link, ir_to_assembly, ir_to_object, objcopy
from ppci.cli.link import create_platform_executable
from ppci.lang.c import c_to_ir
from ppci.ir import Module
from ppci.binutils.objectfile import print_object
from ppci.utils.reporting import TextReportGenerator
import sys

def main():
    with open("sample.c", "r") as source:
        ir_module = c_to_ir(source, "atalla")
        asm_text = ir_to_assembly([ir_module], "atalla")
    with open("sample.s", "w") as f:
        f.write(asm_text)

    # Linking

    obj = ir_to_object([ir_module], "atalla")

    create_platform_executable(obj, "output.elf")

    # Change this to our memory map
    linked = link([obj], layout="examples/riscv/sifive_u.mmap", entry="main")
    print_object(linked)


    objcopy(linked, "coderam", "bin", "output.bin")

if __name__ == "__main__":
    main()
